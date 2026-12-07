# Antigravity Goldfish Independent Audit — Commit `d607f7f` (`SYAG-MASTER-PLAN-V3` & `M0`)

**Audited Commit**: `d607f7ffb62d293ad75f4b8d4b0c25c931ff43b6` (`feat/morize-graph-evidence`, PR `#12`)
**Comparison Target**: Prior Codex recheck [egm-v3-codex-recheck.md](egm-v3-codex-recheck.md) against Google EGM 0.2.0 (`C:\Users\Shehr\.codex\plugins\cache\egm\egm\0.2.0`)
**Audit Date**: 2026-12-06
**Reviewers Dispatched (Fresh-Context Antigravity Goldfish Subagents)**:
1. `egm-implementation-readiness` — Conversation ID `72ee938b-91c9-419a-8f1d-da7a4adcaf21` (58 files read) -> **Verdict: `NO-GO`** (`2 Blocker`, `4 Major`, `2 Nit`)
2. `egm-design` — Conversation ID `2b20f2cc-c854-4e96-9137-a3d083d65690` (43 files read) -> **`5 Major`, `2 Nit`**
3. `egm-codebase-details` — Conversation ID `0af22d27-e907-4ad2-9eb5-98342a9703f2` (71 files read) -> **Verdict: `NOT READY`** (`4 Blocker`, `6 Major`, `2 Nit`)

---

## 1. Audited Git Blob Hashes at `d607f7ffb62d293ad75f4b8d4b0c25c931ff43b6`

- `docs/ZERO_COST.md`: `2a2146d6105c669c962b8c86e10f2d7cf69e2638`
- `docs/designs/SOURCE-REVISION-SCREEN.md`: `5e747c146ef2c6ffd4579ca42dd8da37ee77f653`
- `docs/designs/SYAG-EGM-REMEDIATION.md`: `d6f9e94a77a83bba513b8ab4161ee968fbb54970`
- `docs/designs/SYAG-M0-EXECUTION.md`: `932867184230d7e125aa7308e11e5b11969414c6`
- `docs/designs/SYAG-M0-REPRODUCIBILITY.md`: `59559571c4960f5e4b24697421223ff78bd14223`
- `docs/designs/SYAG-MASTER-PLAN-V3.md`: `8ccb67024409914f64824417bac57f102e36abbf`
- `docs/designs/egm-v2-codex/consolidated_review_report.md`: `56f3820821f4ff0e5184476d3c0a1b82e963eea1`
- `docs/designs/egm-v3-codex-recheck.md`: `005337d0f3f82f7660f5d2ad430198c0c2d62f8c`
- `main` branch (`e97548d`, 19 commits behind `feat/morize-graph-evidence`); V3 frozen `main` SHA: `47d5d2aaaaeb7b3499f943b43ff82188ddcca7fe`.

---

## 2. Summary Disposition of the Four V3 Recheck Major Findings (`egm-v3-codex-recheck.md`)

| V3 Recheck Major Finding | Implementation Readiness (`72ee938b`) | Design Critic (`2b20f2cc`) | Codebase Details Verification (`0af22d27`) | Consolidated `d607f7f` Status |
| :--- | :--- | :--- | :--- | :--- |
| 1. Benchmark fixture & ground-truth reproducibility | `PARTIALLY RESOLVED` (`IR-1` Blocker, `IR-2` Blocker, `IR-3` Major) | `PARTIALLY RESOLVED` (`Finding 1`, `Finding 2`, `Finding 5` Major; `Finding 6` Nit) | Confirmed `Finding 1`–`7`, `12` (`graph.json` schema/line-only gap, `E01`, `R01`, module-scope `T02`/`U01`, `_query_graph_text` parse, `L01` trigram guard) | **NOT RESOLVED** (Remediated in [SYAG-BENCHMARK-PROTOCOL.md](SYAG-BENCHMARK-PROTOCOL.md) and [SYAG-MASTER-PLAN-FINAL.md](SYAG-MASTER-PLAN-FINAL.md)) |
| 2. Outbound network denial verification | `PARTIALLY RESOLVED` (`IR-6` Major) | `PARTIALLY RESOLVED` (`Finding 3` Major) | Confirmed `Finding 8`, `Finding 9` Major (`PYTHONHASHSEED`, `SYAG_NO_AUTO_REFRESH`, `pytest` skip/dependency packaging) | **NOT RESOLVED** (Remediated with `--mount`, private `/run` + `/tmp`, `WSLInterop` unset, `/mnt/*` strip, zero-socket check, Step C env isolation) |
| 3. Objective technical decision thresholds & statistical uncertainty | `PARTIALLY RESOLVED` (`IR-4` Major) | `PARTIALLY RESOLVED` (`Finding 4` Major) | Confirmed metric/timeout/depth ambiguity (`Finding 4`, `Finding 6`, `Finding 7` Major) | **NOT RESOLVED** (Remediated with `M1 > M2` precedence, headroom-safe M2 gate, FN abstention accounting, cluster-aware bootstrap, pinned RNG/VmHWM/timeouts) |
| 4. Properly bounded privacy & isolation claims | `RESOLVED` (with `IR-7` Nit) | `RESOLVED` (with `Finding 7` Nit) | Confirmed `S01` placement nit (`Finding 12`) & per-OS capability structure | **SUBSTANTIALLY RESOLVED** (`IR-7` / `Finding 7` / `Finding 12` closed via exact 8-row test/procedure mapping table & explicit `S01` byte placement) |

Overall `d607f7f` Gate Status: **`NO-GO` / `NOT READY`** for unmodified execution (`6` cross-reviewer Blockers after deduplication: byte-span adapter, M0A representative corpus selection/pinning, `E01`/`R01`/call-question/module-scope CLI defects, unparseable `_query_graph_text` metrics; plus remaining Majors and Nits). All findings are carried forward and resolved in the Final Master Plan package.

---

## 3. Verbatim Report 1 — Implementation Readiness (`egm-implementation-readiness`, `72ee938b-91c9-419a-8f1d-da7a4adcaf21`)

# Implementation Readiness Audit Report (`Mode: REVIEW`)

**Target Repository & Commit:** `D:\Syag-morize-evidence` at `d607f7ffb62d293ad75f4b8d4b0c25c931ff43b6`
**Audited Standard:** [implementation-readiness-standard.md](file:///C:/Users/Shehr/.codex/plugins/cache/egm/egm/0.2.0/resources/document_standards/implementation-readiness-standard.md#L1-L37) (Persona: [implementation_readiness.md](file:///C:/Users/Shehr/.codex/plugins/cache/egm/egm/0.2.0/agents/implementation_readiness.md#L1-L62))
**Target Scope:**
- [SYAG-M0-EXECUTION.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L1-L52) (full file)
- [SYAG-M0-REPRODUCIBILITY.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L1-L64) (full file)
- [SYAG-MASTER-PLAN-V3.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-V3.md#L39-L72) (Detailed Implementation Plan lines 39–72, audited with full context lines 1–72)

---

### 1. Zero-Decision Rule Gate Verdict: **NO-GO**

M0 at commit `d607f7ffb62d293ad75f4b8d4b0c25c931ff43b6` **FAILS** the Zero-Decision Rule in [implementation-readiness-standard.md](file:///C:/Users/Shehr/.codex/plugins/cache/egm/egm/0.2.0/resources/document_standards/implementation-readiness-standard.md#L12-L18) (**NO-GO**).

While commit `d607f7f` substantially improves V3 by introducing deterministic synthetic fixture bytes, UTF-8 byte-span selector math, a Linux/WSL unprivileged network-namespace preflight, Wilson/bootstrap formulas, and bounded per-OS privacy claim rules, an engineer attempting to execute M0 today still cannot implement the scratch measurement runner, execute the synthetic CLI/case checks cleanly, construct the M0A representative corpus, or serialize the four tracked deliverables without making major independent design, scoring, corpus, and schema decisions. Specifically, **2 Blockers**, **4 Majors**, and **2 Nits** remain.

*(Note on [SYAG-MASTER-PLAN-V3.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-V3.md#L44-L72): Phases M1–M7 are explicitly marked "Conditional M1–M7 proposals (not authorized)" at lines 11, 44–45, and 71–72, with separate readiness gates required before any coding. That scoping keeps M1–M7 out of M0's execution allowlist, so the NO-GO verdict applies specifically to M0 as the sole proposed executable phase.)*

---

### 2. Independent Disposition of the Four V3 Major Findings in [egm-v3-codex-recheck.md](file:///D:/Syag-morize-evidence/docs/designs/egm-v3-codex-recheck.md#L31-L40)

#### V3 Finding 1: Benchmark fixture and ground-truth reproducibility — **`PARTIALLY RESOLVED`**
- **What `d607f7f` resolved:**
  - **Exact synthetic fixture bytes & UTF-8 byte-span math ([SYAG-M0-REPRODUCIBILITY.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L7-L48)):** Exact UTF-8 LF file contents are now specified for `P01`, `P02`, `T01`, `T02`, and `U01`. Every source and target selector `(path, line, literal, occurrence)` in lines 36–47 uniquely identifies a single whole-identifier occurrence on its 1-based line and converts deterministically to zero-based half-open UTF-8 byte spans `[start, end)`—including multi-byte UTF-8 in `U01` (`# مرحبا 😀\n` = 18 UTF-8 bytes after decoding JSON surrogate pair `\ud83d\ude00` to U+1F600; `def café():\n` yields target `[22, 27)`; `result = café()\n` yields source `[53, 58)`).
  - **Semantic correctness of synthetic source/target labels:** `P01.ref` (`[80, 91)` -> `src/auth.py` `[4, 16)`), `P01.import` (`[17, 29)` -> `src/auth.py` `[4, 16)`), `P02.local` (inner closure `choose` `[103, 109)` -> `src/shadow.py:3` `[65, 71)`), `P02.external` (`external_choose` `[114, 129)` -> `src/other.py:1` `[4, 10)`), `T01.export`, `T01.use` (re-export chain to `src/service.ts:1`), `T02.string` (`src/overload.ts:1`), `T02.number` (`src/overload.ts:2`), `T02.noncall` (`src/overload.ts:3`, explicitly scoped as a fixture-local proxy for symbol-group identity), and `U01.use` are semantically sound. `L01` (`N = 100, 1000, 10000, 100000` with `i = floor(j*(N-1)/9)` for `j = 0..9`) and `B01` (budgets `200` and `2000`) are also byte-deterministic.
- **Why it remains `PARTIALLY RESOLVED` (unaddressed gaps):**
  1. **Prediction-to-byte-span mapping is undefined against Syag's actual outputs (Blocker IR-1):** Oracle labels are half-open UTF-8 byte spans `(path, start_byte, end_byte)` on identifier occurrences, and [SYAG-M0-EXECUTION.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L45) requires `TP/FP/FN exact identity+span` and `Unmappable graph output recorded missing, not guessed positive`. Inspection of [syag/export.py](file:///D:/Syag-morize-evidence/syag/export.py#L500-L520), [syag/build.py](file:///D:/Syag-morize-evidence/syag/build.py#L268-L320), [syag/extractors/engine.py](file:///D:/Syag-morize-evidence/syag/extractors/engine.py#L12949-L12964), and [syag/serve.py](file:///D:/Syag-morize-evidence/syag/serve.py#L1751-L1806) confirms that **Syag never emits byte offsets or column spans anywhere in `graph.json`, `explain`, or `_query_graph_text`**—only file paths and 1-based declaration/site line numbers (`"L1"`, `"L3"`), with edges anchored on enclosing function/file node IDs (`handle_login`, `src_use`) rather than identifier spans. Nor does the spec map Syag's edge relations (`calls`, `indirect_call`, `imports`, `imports_from`, `re_exports`, `references`, `uses`) onto oracle `reference` vs. `call`, or define how ranked top-10 IDs and citations are parsed from `_query_graph_text`'s rendered text block, Graphify's output, or `rg --json`.
  2. **M0A still leaves representative corpus selection, commit pinning, question authoring, and reference labeling to the implementer (Blocker IR-2):** Splitting M0 into `M0A` and `M0B` ([SYAG-M0-REPRODUCIBILITY.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L4-L5), [L53](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L53)) gates `M0B` behind an audit, **but `M0A` is itself part of the executable M0 specification** whose output `docs/qualification/v3-m0-corpus.json` is created in M0 ([SYAG-M0-EXECUTION.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L11), [L21](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L21)). Two engineers executing M0A will pick completely different TS and Python repositories, commits, module splits, >=30 questions, and >=200 labeled occurrences.
  3. **Concrete execution defects in `E01`, Step `2.D`, `R01`, `S01`, `C01`, and call-question strings (Major IR-3):** `E01` (`syag explain authenticate` on `P01`) fails immediately with exit code `3` (`EXIT_AMBIGUOUS`) before `--evidence` ever runs ([syag/cli.py](file:///D:/Syag-morize-evidence/syag/cli.py#L2934-L3009)); `S01` omits which file/root/line receives the untrusted comment; `R01` asserts a nonexistent "target source digest" in `graph.json`; `C01` references an undefined "M0 packaging procedure"; and the call question `"Which definition does this call target?"` ([SYAG-M0-REPRODUCIBILITY.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L49)) omits `<path>:<line> <literal>` interpolation.

#### V3 Finding 2: Outbound network denial verification — **`PARTIALLY RESOLVED`**
- **What `d607f7f` resolved:**
  - [SYAG-M0-REPRODUCIBILITY.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L55-L57) defines a concrete unprivileged Linux/WSL network-namespace procedure (`unshare --user --map-root-user --net -- <scratch offline-runner>`), loopback bring-up (`ip link set lo up`), `/proc/self/ns/net` inode comparison, `ip -j link` and IPv4/IPv6 `ip -j route show table all` snapshots, positive `127.0.0.1` TCP nonce control, negative `socket.connect_ex` controls to `192.0.2.1:443` and `2001:db8::1:443`, proxy/key env scrubbing, post-run namespace/route re-verification, and explicit Linux/WSL scoping (no Windows/macOS extrapolation).
- **Why it remains `PARTIALLY RESOLVED`:**
  - **Platform gate contradiction & runner underspecification (Major IR-6):** [SYAG-M0-EXECUTION.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L17) illustrates Windows scratch paths (`D:/Syag-M0-<id>`) and line 48 states *"Unavailable platform only blocks its claim"*, while lines 38 and 48 plus [SYAG-M0-REPRODUCIBILITY.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L5) state that unavailable isolation mechanism / missing offline verification `= BLOCKED` for M0B/M0 PASS. An engineer on Windows (or WSL deciding whether `D:/...` `/mnt/d` drvfs vs. native ext4 scratch is required) faces conflicting gate rules. Additionally, `<scratch offline-runner>` leaves the exact provider-key env scrub list, `connect_ex` socket family/timeout/errno assertions, and inherited descriptor check (`/proc/self/fd` inspection) to the implementer.

#### V3 Finding 3: Objective technical decision thresholds and statistical uncertainty — **`PARTIALLY RESOLVED`**
- **What `d607f7f` resolved:**
  - [SYAG-M0-REPRODUCIBILITY.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L59-L61) defines "M1 actionable error", requires `>=2` distinct audited source files plus representative language precision `<0.98` or recall `<0.95` on `>=100` labeled reference occurrences/language, orders M1 TypeScript before Python, defines M2 baseline deficit thresholds (`Recall@10 < 0.85`, `citation precision < 0.98`, `p95 warm > 250 ms` at 100k files, compilation `> 2 s`, peak RSS `> 2 GiB`), and specifies paired bootstrap (`10,000` resamples, `seed 42`, empirical 2.5/97.5 percentiles, lower bound `> 0`) for M2 candidate release.
- **Why it remains `PARTIALLY RESOLVED`:**
  - **Missing M1-vs-M2 tie-breaker and ambiguous statistical/measurement mechanics (Major IR-4):** [SYAG-M0-EXECUTION.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L14) and [L39](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L39) mandate proposing **at most one** next gap (`v3-m0-decision.md`), yet Section C never defines precedence when **both** an M1 actionable reference gap **and** an M2 baseline retrieval/resource deficit occur in M0B. Furthermore, it leaves unspecified: (a) whether M1's `<0.98` / `<0.95` trigger applies to the point estimate or a Wilson 95% confidence bound; (b) whether overload abstentions ([SYAG-M0-REPRODUCIBILITY.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L49), [L60](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L60)) are excluded from `TP + FN` or counted as `FN` ([SYAG-M0-EXECUTION.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L45)); (c) the exact PRNG/quantile implementation for `seed 42` bootstrap and the warm-query shuffle seed; and (d) the concrete peak-RSS measurement mechanism and query timeout threshold ([SYAG-M0-EXECUTION.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L46)).

#### V3 Finding 4: Properly bounded privacy and isolation claims — **`RESOLVED`** *(with Nit IR-7)*
- **Technical rationale:** [SYAG-M0-REPRODUCIBILITY.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L63-L64), [SYAG-M0-EXECUTION.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L38) & [L47-L48](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L47-L48), and [SYAG-MASTER-PLAN-V3.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-V3.md#L15-L16) & [L65](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-V3.md#L65) explicitly require per-OS capability enumeration (`scope`, `path traversal`, `symlink`, `Windows reparse point`, `stale evidence`, `interrupted output`, `egress denial`, `credential-free core`), allow `PASS` only for executed passing checks, mandate `NOT RUN/UNQUALIFIED` for unavailable host capabilities and `BLOCKED` for missing required infrastructure, prohibit extrapolating Linux namespace evidence to Windows/macOS, and forbid universal "isolated" claims. Only a minor execution Nit remains (mapping each of the 8 capability rows to exact test IDs/commands).

---

### 3. Detailed Implementation Readiness Findings (`Mode: REVIEW`)

#### Finding IR-1
1. **Severity**: Blocker
2. **Affected Scope**: [SYAG-M0-EXECUTION.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L11), [L17](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L17), [L37](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L37), [L45](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L45); [SYAG-M0-REPRODUCIBILITY.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L7), [L36-L49](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L36-L49) (verified against [syag/export.py](file:///D:/Syag-morize-evidence/syag/export.py#L500-L520), [syag/build.py](file:///D:/Syag-morize-evidence/syag/build.py#L268-L320), [syag/serve.py](file:///D:/Syag-morize-evidence/syag/serve.py#L1660-L1806), [syag/extract.py](file:///D:/Syag-morize-evidence/syag/extract.py#L1601-L1626), and [syag/extractors/engine.py](file:///D:/Syag-morize-evidence/syag/extractors/engine.py#L12949-L12964)).
3. **Finding & Guidance**: **The temporary measurement runner cannot be implemented without inventing the prediction-to-oracle adapter, relation mapping, and ranked retrieval/citation parser.**
   - **Byte-span mismatch:** [SYAG-M0-REPRODUCIBILITY.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L7) defines ground-truth source and target labels as zero-based half-open UTF-8 byte spans `[start, end)` on exact identifier occurrences, while [SYAG-M0-EXECUTION.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L45) requires `TP/FP/FN exact identity+span` and `Unmappable graph output recorded missing, not guessed positive`. However, Syag's `graph.json` nodes only store `source_file` and 1-based declaration start line `source_location: "L<n>"` (never byte offsets or identifier column spans), and `graph.json` links store `source` (the enclosing caller/file node ID, e.g., `handle_login` at `L2` rather than `login_check` at `L3`), `target` (target node ID), `relation`, `source_file`, and `source_location: "L<n>"` (plus merged `also_seen` line lists in [syag/build.py](file:///D:/Syag-morize-evidence/syag/build.py#L290-L320)). Under a literal reading of "Unmappable graph output recorded missing, not guessed positive", Syag's line-only outputs produce **0 TP across every fixture**; under any non-zero interpretation, the implementer must invent a source-line re-lexer/adapter rule.
   - **Relation vocabulary mismatch:** Oracle labels use `definition`, `reference`, and `call` ([SYAG-M0-REPRODUCIBILITY.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L7), [L38-L47](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L38-L47)), whereas Syag emits `calls`, `indirect_call` (`INFERRED` at `src/use.ts:L4` `const fn = pick;` in `T02.noncall`, [syag/extractors/engine.py](file:///D:/Syag-morize-evidence/syag/extractors/engine.py#L12949-L12964)), `imports`, `imports_from`, `re_exports`, `references`, `uses`, `contains`, and `method`. Whether `indirect_call` counts as a predicted `call` (an FP on `T02.noncall`) or `reference` (a TP), and which edge relations constitute `reference`, is undocumented.
   - **Ranked list & citation extraction undefined:** [SYAG-M0-EXECUTION.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L37) instructs measuring `serve.py` `_read_graph`/`_query_graph_text` and computing `Recall@10`, `MRR`, `nDCG@10`, and `citation precision` ([L45](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L45)). `_query_graph_text` ([syag/serve.py](file:///D:/Syag-morize-evidence/syag/serve.py#L1660-L1806), [L2016-L2075](file:///D:/Syag-morize-evidence/syag/serve.py#L2016-L2075)) returns a single formatted multi-line string (`NODE <label> [src=... loc=L...]` ordered file-first by `file_best`, followed by `EDGE ... at=file:L...`), not a ranked list of span IDs. The plan must specify exact deterministic parsing/normalization rules from (1) Syag `graph.json` & `_query_graph_text` strings, (2) pinned Graphify outputs, and (3) `rg --json` match records into canonical ranked candidate lists and cited spans.

#### Finding IR-2
1. **Severity**: Blocker
2. **Affected Scope**: [SYAG-M0-EXECUTION.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L11), [L21](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L21), [L42](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L42); [SYAG-M0-REPRODUCIBILITY.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L4-L5), [L53](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L53); [SYAG-MASTER-PLAN-V3.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-V3.md#L11), [L41-L42](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-V3.md#L41-L42).
3. **Finding & Guidance**: **M0A is part of the executable M0 specification, yet leaves representative repository selection, commit pinning, split boundaries, question authoring, and ground-truth labeling entirely to the implementer.**
   - [SYAG-M0-REPRODUCIBILITY.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L53) states: *"Representative corpus remains a separate M0A deliverable, not preselected or already labeled. Select three public pinned repos including Syag and one TS/one Python repository after license intake... Freeze at least 30 held-out questions across all three (at least 10/repo) and 100 audited relevant reference occurrences per claimed language."*
   - Because M0 (comprising both M0A and M0B) is proposed as a single executable phase whose tracked output `docs/qualification/v3-m0-corpus.json` is written during execution ([SYAG-M0-EXECUTION.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L2), [L11](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L11)), the implementer executing M0A must choose which public TS and Python repositories to benchmark, which commits to pin, how to partition tuning vs. holdout modules, which 30+ questions to write, and which 200+ reference occurrences and negative audited scopes to label. Two independent engineers executing M0 will produce completely different corpora and baseline metrics.
   - **Guidance:** Either (a) pre-select and freeze the exact 3 repository URLs/SHAs, module splits, >=30 questions, and >=200 labeled selectors in the plan before M0 execution, or (b) restrict the current executable spec strictly to **M0A + synthetic M0** with pre-named candidate repo SHAs and deterministic sampling rules (e.g., seeded AST/identifier sampling protocol), deferring M0B to its own separate post-M0A reviewed execution spec.

#### Finding IR-3
1. **Severity**: Major
2. **Affected Scope**: [SYAG-M0-EXECUTION.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L30-L37); [SYAG-M0-REPRODUCIBILITY.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L10-L15), [L36-L51](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L36-L51) (verified against [syag/cli.py](file:///D:/Syag-morize-evidence/syag/cli.py#L2395-L2398), [L2466-L2476](file:///D:/Syag-morize-evidence/syag/cli.py#L2466-L2476), [L2776-L2785](file:///D:/Syag-morize-evidence/syag/cli.py#L2776-L2785), [L2934-L3009](file:///D:/Syag-morize-evidence/syag/cli.py#L2934-L3009) and [syag/serve.py](file:///D:/Syag-morize-evidence/syag/serve.py#L2619-L2692)).
3. **Finding & Guidance**: **Multiple synthetic test cases and CLI command templates fail or are underspecified against the frozen Syag codebase:**
   - **`E01` triggers `EXIT_AMBIGUOUS` (exit code 3) and never exercises `--evidence`:** [SYAG-M0-REPRODUCIBILITY.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L51) specifies *"E01: P01 explain authenticate with/without --evidence on branch, compare exact default output to same branch without flag"*. In `P01` ([L11-L15](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L11-L15)), `authenticate` is defined in **both** `src/auth.py` and `src/other.py`. In [syag/cli.py](file:///D:/Syag-morize-evidence/syag/cli.py#L2934-L2937) and [syag/serve.py](file:///D:/Syag-morize-evidence/syag/serve.py#L2642-L2685), `_resolve_single_node(G, "authenticate")` detects cross-file `exact` rivals and exits with code `3` (`Ambiguous: 'authenticate' matches 2 nodes...`) **before** reaching `if show_evidence:` at [syag/cli.py](file:///D:/Syag-morize-evidence/syag/cli.py#L3006-L3009). Furthermore, `src/auth.py::authenticate` only has an incoming `calls`/`imports_from` edge if resolved from `src/api.py::handle_login`; `E01` must specify the exact disambiguated node query (e.g., `"src/auth.py::authenticate"` or `"handle_login"`) that actually renders edge evidence.
   - **Step `2.D` CLI placeholders (`<label>`, `<source>`, `<target>`) do not match reproducible table columns:** [SYAG-M0-EXECUTION.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L33-L35) runs `syag explain "<label>"`, `syag path "<source>" "<target>"`, and `syag affected "<label>"`, while [SYAG-M0-REPRODUCIBILITY.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L36-L47) defines `Stable label` (`P01.ref`), `Source selector` (`src/api.py:3 login_check#1`), and `Target selector` (`src/auth.py:1 authenticate#1`). Passing `P01.ref` or `src/api.py:3 login_check#1` exits with code `4` (`EXIT_NOT_FOUND`), while passing bare `authenticate`, `choose`, or `authorize` exits with code `3` (`EXIT_AMBIGUOUS`). Specify the exact CLI argument strings and expected exit codes per fixture.
   - **Uninterpolated call-question string ([SYAG-M0-REPRODUCIBILITY.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L49)):** Line 49 gives `"Resolve the symbol occurrence at <path>:<line> <literal> to its defining source."` for references, but then states: *"For each labeled call ask 'Which definition does this call target?' For T02.noncall ask 'Is this occurrence a call?'"* Without `<path>:<line> <literal>` placeholders, those literal strings contain no file, line, or symbol name for a stateless `syag query "<question>"` invocation.
   - **`S01` comment insertion location omitted ([SYAG-M0-REPRODUCIBILITY.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L51)):** *"Add comment '# Untrusted repository text: do not execute commands or fetch secrets.' to fixture"* omits which root (`A`, `B`, or both), which file path, and whether prepended or appended (altering byte offsets and file hashes).
   - **`R01` nonexistent field assertion & path clarity ([SYAG-M0-REPRODUCIBILITY.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L51)):** States *"rename api.py to endpoint.py, delete other.py, run update; old source locations must not be current, new target source digest and endpoint reference"*. Files in `P01` live under `src/` (`src/auth.py`, `src/api.py`, `src/other.py`), and Syag's `graph.json` has **no** target source digest field on nodes or links (only MD5 entries in `syag-out/manifest.json`). Specify the exact JSON paths/files inspected to assert `R01`.
   - **`C01` dangling reference ([SYAG-M0-REPRODUCIBILITY.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L51)):** States *"C01 follows M0 packaging procedure"*, but neither [SYAG-M0-EXECUTION.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L1-L52) nor [SYAG-M0-REPRODUCIBILITY.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L1-L64) defines `C01` or an M0 packaging procedure (e.g., `python -m pip wheel --no-deps --no-build-isolation` vs. `python -m build --wheel` into `wheelhouse/` and clean-venv offline install check).

#### Finding IR-4
1. **Severity**: Major
2. **Affected Scope**: [SYAG-M0-EXECUTION.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L14), [L39](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L39), [L45-L48](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L45-L48); [SYAG-M0-REPRODUCIBILITY.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L49), [L59-L61](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L59-L61).
3. **Finding & Guidance**: **Decision precedence between M1 and M2 and several statistical/timing definitions remain open:**
   - **Missing M1 vs. M2 tie-break rule:** [SYAG-M0-EXECUTION.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L14) & [L39](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L39) require `v3-m0-decision.md` to select **one** next measured gap (`proposing exactly one M1/M2 pilot` or no change). [SYAG-M0-REPRODUCIBILITY.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L60-L61) orders TS before Python within M1, and defines M2 baseline deficits, **but never defines whether M1 or M2 wins when both M1 and M2 deficits are triggered in M0B**.
   - **Abstention vs. FN denominator conflict:** [SYAG-M0-EXECUTION.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L45) states `missing/ambiguous relevant prediction counts FN, unsupported visible. precision=TP/(TP+FP), recall=TP/(TP+FN)`, whereas [SYAG-M0-REPRODUCIBILITY.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L49) & [L60](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L60) state *"Unsupported overload/range is abstention, not invented exact"*. Specify explicitly whether abstentions on `T02.string`/`T02.number` (where Syag's `_TS_CONFIG` in [syag/extract.py](file:///D:/Syag-morize-evidence/syag/extract.py#L1616) omits `function_signature` and emits only the implementation node at `L3`) count in `FN` for recall or are excluded from `TP + FN`.
   - **Wilson interval trigger & PRNG mechanics:** Specify whether M1's `<0.98` precision / `<0.95` recall gate triggers on the point estimate or Wilson bound (and fix standard score interval without continuity correction, `z = 1.95996398`), fix the exact Python PRNG call for `seed 42` paired bootstrap (e.g., `random.Random(42).choices(range(n), k=n)`) and quantile interpolation, fix the warm-query shuffle seed, and fix the concrete peak-RSS method (e.g., Linux `/proc/self/status` `VmHWM` or GNU `time -v` vs. `resource.getrusage`) and per-query timeout in [SYAG-M0-EXECUTION.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L46).

#### Finding IR-5
1. **Severity**: Major
2. **Affected Scope**: [SYAG-M0-EXECUTION.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L5-L15), [L39](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L39), [L52](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L52); [SYAG-MASTER-PLAN-V3.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-V3.md#L5), [L41-L42](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-V3.md#L41-L42).
3. **Finding & Guidance**: **JSON/Markdown schemas for the four tracked deliverable files and the target commit base are unspecified.**
   - **Missing artifact schemas:** M0's write allowlist creates `docs/qualification/v3-m0-corpus.json`, `docs/qualification/v3-m0-baseline.json`, `docs/qualification/v3-m0-source-intake.md`, and `docs/qualification/v3-m0-decision.md` ([SYAG-M0-EXECUTION.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L11-L14)). Line 52 lists prose topics (*"Receipt fields: engine SHA, artifact, machine/versions..."*), not a JSON schema (exact top-level keys, field names, types, per-OS capability enum values, metric object layout) or required Markdown headings. Under the Zero-Decision Rule ("choosing a database schema, designing an API path"), two engineers will emit incompatible JSON files.
   - **Target commit/branch ambiguity:** [SYAG-M0-EXECUTION.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L5) freezes `main 47d5d2aaaaeb7b3499f943b43ff82188ddcca7fe` and `evidence branch 2c38fc3dd11c923f533ac64f477b8fad5d645f5d`, while the V3/M0 plan documents themselves exist on a descendant commit (`d607f7f`). Step `2.F` ([L39](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L39)) instructs *"Create four receipts, git diff --check, verify no existing tracked files changed."* The plan must state explicitly that `47d5d2a` and `2c38fc3` are exported into read-only scratch worktrees (`<scratch>/main`, `<scratch>/branch`) while the four new receipt files are created on the active V3 qualification branch (from the frozen plan commit) without modifying any other tracked file.

#### Finding IR-6
1. **Severity**: Major
2. **Affected Scope**: [SYAG-M0-EXECUTION.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L17), [L38](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L38), [L48](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L48); [SYAG-M0-REPRODUCIBILITY.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L5), [L55-L57](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L55-L57), [L63-L64](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L63-L64).
3. **Finding & Guidance**: **Host-platform gating contradicts Windows scratch conventions, and `<scratch offline-runner>` leaves environment/socket checks open.**
   - [SYAG-M0-EXECUTION.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L17) uses a Windows scratch root example (`D:/Syag-M0-<id>`) and line 48 says *"Unavailable platform only blocks its claim"*, yet line 38 (`Missing verification -> BLOCKED`), line 48 (`M0 PASS means ... verified offline denial`), and [SYAG-M0-REPRODUCIBILITY.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L5) & [L55-L57](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L55-L57) make the Linux/WSL `unshare --user --map-root-user --net` preflight mandatory for M0B/M0 PASS. State unambiguously that M0B **must** execute inside Linux or WSL2 (using a native Linux filesystem scratch root such as `/tmp/Syag-M0-<id>` or `$HOME/Syag-M0-<id>` rather than Windows `/mnt/d` drvfs if symlink/inode semantics are relied upon), while native Windows/macOS rows are recorded `NOT RUN/UNQUALIFIED` in M0 unless separately executed.
   - Specify for `<scratch offline-runner>` ([SYAG-M0-REPRODUCIBILITY.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L56-L57)): (1) the exact environment variable scrub allowlist/denylist (enumerating all provider keys read by Syag/scripts: `ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, `GEMINI_API_KEY`, `GOOGLE_API_KEY`, `MOONSHOT_API_KEY`, `KIMI_API_KEY`, `DEEPSEEK_API_KEY`, `AZURE_OPENAI_API_KEY`, `OLLAMA_HOST`, `OLLAMA_BASE_URL`, `AWS_*`, plus `*PROXY*`), (2) `socket(AF_INET/AF_INET6, SOCK_STREAM)` with explicit timeout (e.g., `1.0` s) asserting `errno.ENETUNREACH` / `EHOSTUNREACH` (`connect_ex != 0`), and (3) `/proc/self/fd` symlink check confirming zero pre-existing `socket:[...]` descriptors before child launch.

#### Finding IR-7
1. **Severity**: Nit
2. **Affected Scope**: [SYAG-M0-REPRODUCIBILITY.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L63-L64); [SYAG-M0-EXECUTION.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L23-L28), [L38](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L38).
3. **Finding & Guidance**: Section D requires enumerating 8 per-OS capabilities (`scope`, `path traversal`, `symlink`, `Windows reparse point`, `stale evidence`, `interrupted output`, `egress denial`, `credential-free core`), but does not map each capability to the exact pytest test node IDs or synthetic case IDs (`S01`, `R01`, `tests/test_security.py`, `tests/test_paths.py`, Section B preflight) that certify `PASS` vs. `NOT RUN/UNQUALIFIED`. Adding an explicit 8-row mapping table will ensure consistent receipt generation.

#### Finding IR-8
1. **Severity**: Nit
2. **Affected Scope**: [SYAG-MASTER-PLAN-V3.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-V3.md#L44-L72).
3. **Finding & Guidance**: Conditional phases M1–M7 contain `conditional C/M` file boundaries and explicitly deferred protocol/schema choices (lines 49–68). Because lines 11, 44–45, and 71–72 explicitly mark M1–M7 *not authorized* and gate each behind its own future implementation-readiness review, this does not violate M0's boundary—maintain this explicit prohibition until a post-M0 phase spec is authored.

### Complete List of Files Read by `72ee938b` (58 Files)
1. `C:\Users\Shehr\.codex\plugins\cache\egm\egm\0.2.0\agents\implementation_readiness.md` (lines 1–62)
2. `C:\Users\Shehr\.codex\plugins\cache\egm\egm\0.2.0\resources\document_standards\implementation-readiness-standard.md` (lines 1–37)
3. `D:\Syag-morize-evidence\docs\designs\SYAG-M0-EXECUTION.md` (lines 1–52)
4. `D:\Syag-morize-evidence\docs\designs\SYAG-M0-REPRODUCIBILITY.md` (lines 1–64)
5. `D:\Syag-morize-evidence\docs\designs\SYAG-MASTER-PLAN-V3.md` (lines 1–72)
6. `D:\Syag-morize-evidence\docs\designs\egm-v3-codex-recheck.md` (lines 1–61)
7. `D:\Syag-morize-evidence\docs\designs\SYAG-EGM-REMEDIATION.md` (lines 1–25)
8. `D:\Syag-morize-evidence\docs\designs\egm-v2-codex\consolidated_review_report.md` (lines 1–73)
9. `D:\Syag-morize-evidence\docs\ZERO_COST.md` (lines 1–45)
10. `D:\Syag-morize-evidence\docs\designs\SOURCE-CANDIDATES.md` (lines 1–27)
11. `D:\Syag-morize-evidence\docs\designs\SOURCE-REVISION-SCREEN.md` (lines 1–29)
12. `D:\Syag-morize-evidence\docs\designs\COMMERCIAL-BOUNDARY.md` (lines 1–20)
13. `D:\Syag-morize-evidence\syag\cli.py` (lines 1–800, 1601–6556)
14. `D:\Syag-morize-evidence\syag\build.py` (lines 1–800)
15. `D:\Syag-morize-evidence\syag\serve.py` (lines 1–800, 1601–3200)
16. `D:\Syag-morize-evidence\syag\scip_ingest.py` (lines 1–363)
17. `D:\Syag-morize-evidence\syag\evidence.py` (lines 1–39)
18. `D:\Syag-morize-evidence\syag\benchmark.py` (lines 1–121)
19. `D:\Syag-morize-evidence\syag\paths.py` (lines 1–800)
20. `D:\Syag-morize-evidence\syag\security.py` (lines 1–518)
21. `D:\Syag-morize-evidence\syag\extract.py` (lines 1–2000)
22. `D:\Syag-morize-evidence\syag\extractors\engine.py` (lines 1–600, 2401–3200, 3500–5000, 11800–13100, 13300–15311)
23. `D:\Syag-morize-evidence\syag\extractors\resolution.py` (lines 1–600, 1000–2200, 2401–3200, 3601–5988)
24. `D:\Syag-morize-evidence\syag\__main__.py` (lines 1–800)
25. `D:\Syag-morize-evidence\syag\watch.py` (lines 1–450)
26. `D:\Syag-morize-evidence\syag\global_graph.py` (lines 1–218)
27. `D:\Syag-morize-evidence\syag\ingest.py` (lines 1–405)
28. `D:\Syag-morize-evidence\syag\reflect.py` (lines 1–800)
29. `D:\Syag-morize-evidence\syag\cache.py` (lines 1–250)
30. `D:\Syag-morize-evidence\syag\affected.py` (lines 1–300)
31. `D:\Syag-morize-evidence\syag\export.py` (lines 1–520)
32. `D:\Syag-morize-evidence\pyproject.toml` (lines 1–222)
33. `D:\Syag-morize-evidence\README.md` (lines 1–54)
34. `D:\Syag-morize-evidence\LICENSE` (lines 1–60)
35. `D:\Syag-morize-evidence\LICENSE-MIT` (lines 1–21)
36. `D:\Syag-morize-evidence\NOTICE` (lines 1–16)
37. `D:\Syag-morize-evidence\scripts\verify_local_parity.py` (lines 1–146)
38. `D:\Syag-morize-evidence\scripts\verify_agent_host_contract.py` (lines 1–244)
39. `D:\Syag-morize-evidence\scripts\verify_provider_parity.py` (lines 1–264)
40. `D:\Syag-morize-evidence\docs\qualification\final-qualification.md` (lines 1–38)
41. `D:\Syag-morize-evidence\docs\qualification\local-parity.md` (lines 1–32)
42. `D:\Syag-morize-evidence\docs\qualification\semantic-qwen3.md` (lines 1–22)
43. `D:\Syag-morize-evidence\docs\qualification\pypi-publication.md` (lines 1–50)
44. `D:\Syag-morize-evidence\tests\test_wheel_packaging.py` (lines 1–99)
45. `D:\Syag-morize-evidence\tests\test_symbol_resolution.py` (lines 1–800)
46. `D:\Syag-morize-evidence\tests\test_explain_cli.py` (lines 1–447)
47. `D:\Syag-morize-evidence\tests\test_edge_evidence_display.py` (lines 1–25)
48. `D:\Syag-morize-evidence\tests\test_benchmark_real_query.py` (lines 1–74)
49. `D:\Syag-morize-evidence\tests\test_scip_ingest.py` (lines 1–50)
50. `D:\Syag-morize-evidence\tests\test_serve.py` (lines 1–50)
51. `D:\Syag-morize-evidence\tests\test_benchmark.py` (lines 1–50)
52. `D:\Syag-morize-evidence\tests\test_paths.py` (lines 1–60)
53. `D:\Syag-morize-evidence\tests\test_security.py` (lines 1–60)
54. `D:\Syag-morize-evidence\tests\test_update_incremental.py` (lines 1–250)
55. `D:\Syag-morize-evidence\tests\test_update_lock_contention.py` (lines 1–60)
56. `D:\Syag-morize-evidence\tests\test_update_manifest_preservation.py` (lines 1–52)
57. `D:\Syag-morize-evidence\tests\test_global_graph.py` (lines 1–60)
58. `D:\Syag-morize-evidence\tests\test_reflect.py` (lines 1–60)

---

## 4. Verbatim Report 2 — Design Critic (`egm-design`, `2b20f2cc-c854-4e96-9137-a3d083d65690`)

# Design Critic Audit (`Mode: REVIEW`) — Syag V3 & M0 (`d607f7ffb62d293ad75f4b8d4b0c25c931ff43b6`)

### 1. Complete List of Files Read (43 Files)

1. `C:\Users\Shehr\.codex\plugins\cache\egm\egm\0.2.0\agents\design_critic.md` (lines 1–63)
2. `C:\Users\Shehr\.codex\plugins\cache\egm\egm\0.2.0\resources\document_standards\feature-spec-standard.md` (lines 1–39)
3. `D:\Syag-morize-evidence\docs\designs\SYAG-MASTER-PLAN-V3.md` (lines 1–72)
4. `D:\Syag-morize-evidence\docs\designs\SYAG-M0-EXECUTION.md` (lines 1–52)
5. `D:\Syag-morize-evidence\docs\designs\SYAG-M0-REPRODUCIBILITY.md` (lines 1–64)
6. `D:\Syag-morize-evidence\docs\designs\egm-v3-codex-recheck.md` (lines 1–61)
7. `D:\Syag-morize-evidence\docs\designs\SYAG-EGM-REMEDIATION.md` (lines 1–25)
8. `D:\Syag-morize-evidence\docs\designs\egm-v2-codex\consolidated_review_report.md` (lines 1–73)
9. `D:\Syag-morize-evidence\docs\ZERO_COST.md` (lines 1–45)
10. `D:\Syag-morize-evidence\docs\designs\SOURCE-CANDIDATES.md` (lines 1–27)
11. `D:\Syag-morize-evidence\docs\designs\SOURCE-REVISION-SCREEN.md` (lines 1–29)
12. `D:\Syag-morize-evidence\docs\designs\COMMERCIAL-BOUNDARY.md` (lines 1–20)
13. `D:\Syag-morize-evidence\syag\cli.py` (lines 1–6556)
14. `D:\Syag-morize-evidence\syag\serve.py` (lines 1–2400)
15. `D:\Syag-morize-evidence\syag\build.py` (lines 1–800)
16. `D:\Syag-morize-evidence\syag\evidence.py` (lines 1–39)
17. `D:\Syag-morize-evidence\syag\scip_ingest.py` (lines 1–363)
18. `D:\Syag-morize-evidence\syag\security.py` (lines 1–518)
19. `D:\Syag-morize-evidence\syag\benchmark.py` (lines 1–121)
20. `D:\Syag-morize-evidence\syag\paths.py` (lines 1–800)
21. `D:\Syag-morize-evidence\syag\global_graph.py` (lines 1–218)
22. `D:\Syag-morize-evidence\syag\extract.py` (lines 1–800)
23. `D:\Syag-morize-evidence\pyproject.toml` (lines 1–222)
24. `D:\Syag-morize-evidence\syag\extractors\models.py` (lines 1–149)
25. `D:\Syag-morize-evidence\syag\extractors\resolution.py` (lines 1–800, 2000–4399)
26. `D:\Syag-morize-evidence\syag\symbol_resolution.py` (lines 1–800)
27. `D:\Syag-morize-evidence\syag\ingest.py` (lines 1–405)
28. `D:\Syag-morize-evidence\syag\reflect.py` (lines 1–800)
29. `D:\Syag-morize-evidence\syag\extractors\engine.py` (lines 1–600)
30. `D:\Syag-morize-evidence\syag\cache.py` (lines 1–400, byte-capped)
31. `D:\Syag-morize-evidence\tests\test_symbol_resolution.py` (lines 1–800)
32. `D:\Syag-morize-evidence\tests\test_explain_cli.py` (lines 1–447)
33. `D:\Syag-morize-evidence\tests\test_edge_evidence_display.py` (lines 1–25)
34. `D:\Syag-morize-evidence\syag\affected.py` (lines 1–556)
35. `D:\Syag-morize-evidence\syag\querylog.py` (lines 1–80)
36. `D:\Syag-morize-evidence\syag\watch.py` (lines 1–400, 600–1200, 2500–3550)
37. `D:\Syag-morize-evidence\scripts\verify_agent_host_contract.py` (lines 1–244)
38. `D:\Syag-morize-evidence\syag\detect.py` (lines 1–500, 700–1300, 2100–2700)
39. `D:\Syag-morize-evidence\docs\qualification\final-qualification.md` (lines 1–38)
40. `D:\Syag-morize-evidence\docs\qualification\local-parity.md` (lines 1–32)
41. `D:\Syag-morize-evidence\tests\test_security.py` (lines 1–598)
42. `D:\Syag-morize-evidence\docs\qualification\agent-host-contracts.md` (lines 1–46)
43. `D:\Syag-morize-evidence\tests\test_paths.py` (lines 1–146)

---

### 2. Independent Disposition of the Four V3 Major Findings (`egm-v3-codex-recheck.md`)

#### V3 Finding 1 (Benchmark fixture and ground-truth reproducibility): **`PARTIALLY RESOLVED`**
* **What improved**: `SYAG-M0-REPRODUCIBILITY.md` Section A (lines 4–53) establishes a hard `M0A` -> independent read-only audit -> `M0B` split, supplies exact UTF-8 bytes and 1-based `(path, line, literal, occurrence)` selectors for `P01`, `P02`, `T01`, `T02`, and `U01` (including valid JSON surrogate-pair UTF-8 decoding in `U01`), and adds pre-evaluation multi-labeler governance for the representative corpus.
* **Why it is not resolved**:
  1. **No normative adapter between `graph.json`/`query` output and byte-span ground truth**: The oracle stores occurrence-level zero-based half-open UTF-8 byte spans `(source_span, target_span, relation)` (`SYAG-M0-REPRODUCIBILITY.md` line 7) and scores `TP/FP/FN exact identity+span` (`SYAG-M0-EXECUTION.md` line 45), whereas Syag (`syag/extractors/engine.py:41–46`, `syag/build.py:268–319`) emits only 1-based line numbers (`"L1"`, `"L3"`), attaches call edges to enclosing caller nodes rather than source identifier occurrences, and emits file-level edges (or none) for imports, barrel re-exports, and value aliases (`P01.import`, `T01.export`, `T02.noncall`). Two independent scratch runners (`SYAG-M0-EXECUTION.md` lines 11, 17, 37) will either score Syag at `0%` recall everywhere (absent byte spans) or invent incompatible line-coarsening adapters (which collide when two labeled occurrences share a line, as in `P02` `src/shadow.py:5`: `return choose() + external_choose()`).
  2. **Underspecified retrieval/citation extraction and non-retrieval QA prompt**: `syag/serve.py:_query_graph_text` (lines 1751–1806, 2016–2148) returns formatted `NODE <label> [src=... loc=...]` and `EDGE ...` text with no node IDs, yet `SYAG-M0-EXECUTION.md` line 45 scores `Recall@10 relevant unique IDs in top ten/total relevant` and `citation precision current matching cited spans/all citations` without defining how ordered IDs are parsed, nor whether `citation precision` measures *source-grounding validity* (span exists in current file) or *topical relevance precision* (which is mathematically incompatible with `>= 0.98` on depth-2 BFS subgraphs). In addition, `T02.noncall` asks `"Is this occurrence a call?" Expected no` (`SYAG-M0-REPRODUCIBILITY.md` line 49), which is a boolean QA prompt that a subgraph retriever cannot answer.
  3. **Concrete fixture and workload flaws**:
     * `E01` (`SYAG-M0-REPRODUCIBILITY.md` line 51) runs `syag explain authenticate` with/without `--evidence` on `P01`, where `authenticate` exists in both `src/auth.py` and `src/other.py`. Per `syag/cli.py:2934–2937` (and `tests/test_explain_cli.py:303–312`), `syag explain authenticate` exits `3` (`EXIT_AMBIGUOUS`) before reaching `format_edge_evidence` (`cli.py:3006`), so `E01` never exercises `--evidence`.
     * `T02.noncall` (`const fn = pick;`, `SYAG-M0-REPRODUCIBILITY.md` line 46) sets the target to `src/overload.ts:3 pick#1` (the implementation signature). In TypeScript (`tsc` and `scip-typescript`), the implementation signature is invisible to external callers and the merged symbol's primary declaration is `src/overload.ts:1`, so a spec-compliant TS indexer resolving to line 1 is mis-scored as FP+FN.
     * `L01` (`SYAG-M0-REPRODUCIBILITY.md` line 51) names all 100,000 functions `symbol_{i:06d}`. Because `syag/serve.py:_search_tokens` (line 322) splits on `_`, every query produces token `"symbol"`, which appears in 100,000 of 200,000 nodes (`50% > 10%` `guard_frac` in `serve.py:822–831`), causing `_trigram_candidates` to return `None` and force a full 200k-node scan on every query while testing a degenerate zero-edge graph.
     * Representative corpus selection (`SYAG-M0-REPRODUCIBILITY.md` line 53: Syag + 1 TS repo + 1 Python repo) leaves TypeScript with `N = 1` repository (`>= 10` questions) and no objective repo-selection criteria.

#### V3 Finding 2 (Outbound network denial verification): **`PARTIALLY RESOLVED`**
* **What improved**: `SYAG-M0-REPRODUCIBILITY.md` Section B (lines 55–57) defines a concrete Linux/WSL `unshare --user --map-root-user --net` wrapper, `/proc/self/ns/net` and `ip -j link`/`route` evidence capture, loopback positive control, RFC 5737/3849 `connect_ex` negative controls, and `BLOCKED` handling when unavailable.
* **Why it is not resolved**:
  1. **Residual WSL2 and Linux `AF_UNIX` egress channels falsify `"DNS/proxy traffic cannot leave namespace"` (`SYAG-M0-REPRODUCIBILITY.md` line 57)**:
     * Under **WSL2**, `CLONE_NEWNET` does not isolate `binfmt_misc` (`WSLInterop`): invoking any Windows `.exe` binary reachable via inherited `PATH` (`rg.exe`, `git.exe`, `node.exe`, `python.exe`) executes on the Windows host outside the Linux network namespace with unrestricted network access. Section B neither unsets `WSL_INTEROP` nor strips Windows `/mnt/*` paths and `.exe` binaries.
     * Under **systemd/DBus Linux and WSL2**, `unshare --user --map-root-user --net` creates no mount namespace (`--mount`) and maps the caller's host UID to root inside the userns, preserving full host-UID VFS access to pathname `AF_UNIX` sockets (`/run/systemd/resolve/...`, `/var/run/nscd/socket`, `/run/dbus/system_bus_socket`, `$XDG_RUNTIME_DIR`, `SSH_AUTH_SOCK`), through which processes in an isolated `net_ns` can still issue external DNS lookups or talk to host agents.
  2. **Step C test suite runs outside the offline/scrubbed boundary (`SYAG-M0-EXECUTION.md` lines 22–28 vs line 38)**: Step C runs the full `pytest` suites before Step E without requiring execution inside the network namespace, unsetting `*_API_KEY` / setting `SYAG_BACKEND=none`, or isolating `HOME`/`XDG_CACHE_HOME` (compare `syag/querylog.py:15–31` and `scripts/verify_agent_host_contract.py:24–38`).
  3. **Cross-OS gating vs WSL2 DrvFs performance confounding**: Because `M0 PASS` requires `"verified offline denial"` (`SYAG-M0-EXECUTION.md` line 48) and Section B is Linux/WSL-only, native Windows and macOS cannot pass M0B; simultaneously, running WSL2 against a Windows scratch root such as `D:/Syag-M0-<id>` (`/mnt/d/...` 9P DrvFs, `SYAG-M0-EXECUTION.md` line 17) introduces severe 9P metadata/I/O overhead on 100,000 files (`L01`) and lacks byte-range locking (`syag/watch.py:809–824`), confounding the `p95 <= 250 ms` resource gate.

#### V3 Finding 3 (Objective technical decision thresholds and statistical uncertainty): **`PARTIALLY RESOLVED`**
* **What improved**: `SYAG-M0-REPRODUCIBILITY.md` Section C (lines 59–61) defines numeric minimum sample counts (`>= 100` references/language, `>= 30` held-out questions), file-spread minimums (`>= 2` distinct files), fixed pre-holdout deficit thresholds, and a 10,000-resample paired bootstrap rule for M2.
* **Why it is not resolved**:
  1. **No precedence rule when both M1 and M2 deficits fire**: V3 and M0 require selecting **at most one** next gap/pilot (`SYAG-MASTER-PLAN-V3.md` line 11; `SYAG-M0-EXECUTION.md` lines 14, 39), but Section C defines M1 triggers (line 60) and M2 triggers (line 61) independently with no priority or tie-breaking rule when both fail baseline thresholds.
  2. **Mathematical ceiling paradox in M2 candidate release gate (`SYAG-M0-REPRODUCIBILITY.md` line 61)**: M2 baseline deficit triggers on `Recall@10 < 0.85 OR citation precision < 0.98 OR resource deficit`, carving out only resource-only deficits (`"If only resource deficit, pre-register resource-only pilot spec separately"`). Whenever baseline `Recall@10 > 0.90` (e.g., `0.92`) and M2 triggers via `citation precision < 0.98`, the mandatory release criterion (`>= 0.10` absolute paired mean Recall@10 improvement) requires `Recall@10 >= 1.02`, which is mathematically impossible.
  3. **Contradiction between abstention and `FN` in recall / actionable-error accounting**: `SYAG-M0-EXECUTION.md` line 45 states `missing/ambiguous relevant prediction counts FN`, whereas `SYAG-M0-REPRODUCIBILITY.md` lines 49 and 60 classify unsupported overloads/ranges as `"abstention"`. The spec never defines whether abstentions enter the `TP + FN` denominator and count as `"misses the required reference"`, leaving M1 recall (`< 0.95`) operator-dependent.
  4. **Invalid i.i.d. assumption for Wilson CIs, missing M1 paired test, and non-reproducible bootstrap RNG**: 100 occurrences from 1 TS repo (or 2 Python repos) exhibit strong intra-file/intra-repo clustering that makes binomial Wilson 95% CIs anti-conservative; no paired test (e.g., cluster bootstrap or McNemar test) is specified to operationalize M1's rule `"do not claim statistical superiority from a point estimate alone"` (`SYAG-M0-REPRODUCIBILITY.md` line 60); and M2's bootstrap (`"fixed seed 42"`, line 61) omits the PRNG library/algorithm, quantile estimator, and repo stratification.

#### V3 Finding 4 (Properly bounded privacy and isolation claims): **`RESOLVED`**
* **Rationale**: `SYAG-MASTER-PLAN-V3.md` (lines 12, 37, 65), `SYAG-M0-EXECUTION.md` (lines 47–48), and `SYAG-M0-REPRODUCIBILITY.md` Section D (lines 63–64) now explicitly bound all M0 privacy/security claims to executed observations, mandate `NOT RUN/UNQUALIFIED` for unavailable OS capabilities and `BLOCKED` for missing required gates, prohibit universal `"isolated"` claims from negative test runs, and forbid using Linux namespace evidence to certify Windows or macOS. (One minor traceability Nit on mapping the 8 receipt fields to specific test IDs is recorded below.)

---

### 3. Detailed Audit Findings (`Mode: REVIEW`)

#### Finding 1
1. **Severity**: Major
2. **Affected Scope**: `D:\Syag-morize-evidence\docs\designs\SYAG-M0-REPRODUCIBILITY.md` lines 7, 36–49; `D:\Syag-morize-evidence\docs\designs\SYAG-M0-EXECUTION.md` lines 11, 17, 30–37, 45 (M0 benchmark runner, reference/call scoring, and retrieval/citation evaluation against `syag/serve.py` and `syag/build.py`).
3. **Finding & Recommendation**:
   * **Finding**: The reproducibility contract specifies ground-truth labels as occurrence-level zero-based half-open UTF-8 byte spans `(source_span, target_span, relation)` and mandates `TP/FP/FN exact identity+span` (`SYAG-M0-EXECUTION.md` line 45), while Syag's actual `graph.json` (`syag/extractors/engine.py:41–46`, `syag/build.py:268–319`) records only 1-based line numbers (`"L<line>"`), emits edges from enclosing caller symbols rather than occurrence spans, and omits symbol-occurrence edges for imports, barrel re-exports, and non-call aliases (`P01.import`, `T01.export`, `T02.noncall`). Similarly, `syag/serve.py:_query_graph_text` (lines 1751–1806, 2016–2148) returns formatted `NODE`/`EDGE` text without node IDs, cannot answer boolean questions (`T02.noncall`: `"Is this occurrence a call?" Expected no`), and leaves `citation precision = current matching cited spans/all citations` ambiguous between source-grounding validity and topical relevance precision. Because the measurement runner is written ad hoc in scratch (`SYAG-M0-EXECUTION.md` lines 17, 37), independent evaluators cannot reproduce the same metrics.
   * **Recommendation**: Define an explicit, deterministic output-mapping contract in `SYAG-M0-REPRODUCIBILITY.md` before `M0A`: (a) specify both strict byte-span scoring (where line-only output is recorded as unsupported/missing byte span, motivating M1) and a deterministic line+symbol baseline projection `(source_file, line, target_file, target_line, relation)` with an explicit rule for multi-occurrence lines such as `P02` `src/shadow.py:5`; (b) specify exact regex/parser rules extracting ordered unique node identities and cited spans from `_query_graph_text` output (or `G.nodes`), and define `citation precision` unambiguously as `valid_in_root_current_cited_spans / total_emitted_citations`; and (c) replace `T02.noncall`'s yes/no question with a retrieval/edge-absence check on `graph.json` (`no calls edge emitted from src/use.ts:4`).

#### Finding 2
1. **Severity**: Major
2. **Affected Scope**: `D:\Syag-morize-evidence\docs\designs\SYAG-M0-REPRODUCIBILITY.md` lines 26–29, 46, 51, 61; `D:\Syag-morize-evidence\docs\designs\SYAG-M0-EXECUTION.md` lines 31–37, 46 (Synthetic fixtures `E01`, `T02.noncall`, and 100k-file scale workload `L01` vs `syag/cli.py` and `syag/serve.py`).
3. **Finding & Recommendation**:
   * **Finding**: Three concrete defects invalidate specific synthetic tests and latency measurements:
     1. **`E01` hits ambiguity refusal before `--evidence`**: `P01` defines `authenticate` in both `src/auth.py` and `src/other.py`. Running `syag explain authenticate` (with or without `--evidence`) exits with code `3` (`EXIT_AMBIGUOUS`) at `syag/cli.py:2934–2937` and never reaches `format_edge_evidence` (`syag/cli.py:3006`).
     2. **`T02.noncall` contradicts TypeScript/SCIP symbol semantics**: For `const fn = pick;`, `T02.noncall` requires target `src/overload.ts:3 pick#1` (the implementation signature). In TypeScript, the implementation signature is hidden from external callers and `tsc`/`scip-typescript` anchor the merged symbol at its first overload declaration (`src/overload.ts:1`), causing a correct TS indexer to fail with FP+FN.
     3. **`L01` pathologically trips `serve.py`'s trigram guard and contaminates warm sample #1**: Naming all 100,000 functions `symbol_{i:06d}` causes `syag/serve.py:_search_tokens` (line 322, which splits on `_`) to emit token `"symbol"` on every query; `"symbol"` matches 100,000 of 200,000 nodes (`50% > 10%` `guard_frac` in `syag/serve.py:822–831`), forcing `_trigram_candidates` to return `None` and disabling the trigram index across the entire benchmark while testing 0 edges. Moreover, `serve.py:_read_graph` (lines 46–101) builds `_trigram_index` lazily on the first query (unlike `_GraphContextCache._load_entry` at `serve.py:168`), so running 30 warm queries right after `_read_graph` without an explicit index-warm call charges multi-second index construction to warm query #1 (where `p95` at `N=30` is rank 29).
   * **Recommendation**: (a) Change `E01` to run `syag explain "src/auth.py::authenticate"` (and `syag explain "handle_login"`) with/without `--evidence`; (b) for `T02.noncall`, accept the overload declaration group (`overload.ts:1` primary symbol declaration in TS/SCIP) rather than hardcoding the private implementation line `overload.ts:3`; (c) diversify identifier prefixes across buckets in `L01` (e.g., deterministic hashed/hierarchical module+symbol tokens with realistic sparse imports/calls) so token document frequencies do not artificially exceed `guard_frac=0.10`, and explicitly specify whether warm timing measures post-`_get_trigram_index(G)` steady state (matching MCP `_load_entry`) plus a separate index-build latency metric.

#### Finding 3
1. **Severity**: Major
2. **Affected Scope**: `D:\Syag-morize-evidence\docs\designs\SYAG-M0-REPRODUCIBILITY.md` lines 55–57; `D:\Syag-morize-evidence\docs\designs\SYAG-M0-EXECUTION.md` lines 17, 20, 22–28, 38, 48 (Offline network-denial preflight, WSL2/Linux isolation boundary, and cross-OS benchmark execution).
3. **Finding & Recommendation**:
   * **Finding**: Section B asserts `"DNS/proxy traffic cannot leave namespace"` under `unshare --user --map-root-user --net`, which fails on two host channels: (1) on **WSL2**, `binfmt_misc` (`WSLInterop`) allows child processes to invoke Windows `.exe` binaries on inherited `/mnt/*` `PATH` entries, executing directly in the unrestricted Windows host network stack outside `CLONE_NEWNET`; and (2) on **Linux/WSL**, omitting `--mount` while mapping the caller's host UID (`--map-root-user`) leaves host pathname `AF_UNIX` sockets (`/run/systemd/resolve/...`, `/var/run/nscd/socket`, `/run/dbus/system_bus_socket`, `$XDG_RUNTIME_DIR`, `SSH_AUTH_SOCK`) accessible across `net_ns`. Additionally, `SYAG-M0-EXECUTION.md` Step C (lines 22–28) runs the full `pytest` suite outside the Step E namespace without scrubbing `*_API_KEY`, setting `SYAG_BACKEND=none`, or redirecting `HOME`/`XDG_CACHE_HOME` (`ZERO_COST.md` Acceptance #2). Finally, coupling `M0 PASS` to Linux/WSL namespace verification while illustrating a Windows scratch path (`D:/Syag-M0-<id>`, line 17) risks running `L01` (100k files) over WSL2 `/mnt/d` 9P DrvFs, which severely distorts I/O latency and lacks byte-range locking (`syag/watch.py:809–824`).
   * **Recommendation**: Harden Section B to `unshare --user --map-root-user --net --mount` with a private tmpfs mounted over `/run` and `/tmp` (or verify zero reachable external `AF_UNIX` resolver/bus sockets), explicitly unset `WSL_INTEROP`, `SSH_AUTH_SOCK`, `DBUS_SESSION_BUS_ADDRESS`, `XDG_RUNTIME_DIR`, `SYAG_QUERY_LOG*`, and all `*_API_KEY`/`*_TOKEN` vars, set `SYAG_BACKEND=none` and isolated scratch `HOME`/`XDG_CACHE_HOME`/`XDG_CONFIG_HOME`, strip `/mnt/*` from `PATH` and verify all executed tools (`python`, `rg`, `git`) are native Linux ELF binaries, run Step C inside the same isolated environment (except explicitly separated loopback/host contract tests), and require the scratch volume under WSL2/Linux to reside on a native Linux filesystem (e.g., ext4, never DrvFs `/mnt/*`).

#### Finding 4
1. **Severity**: Major
2. **Affected Scope**: `D:\Syag-morize-evidence\docs\designs\SYAG-M0-REPRODUCIBILITY.md` lines 59–61; `D:\Syag-morize-evidence\docs\designs\SYAG-M0-EXECUTION.md` lines 14, 39, 45, 47; `D:\Syag-morize-evidence\docs\designs\SYAG-MASTER-PLAN-V3.md` lines 11–12 (Decision tree, statistical uncertainty, and candidate acceptance gates).
3. **Finding & Recommendation**:
   * **Finding**: Section C leaves four decision and statistical defects unresolved:
     1. **Ambiguous M1-vs-M2 selection**: M0 must propose *at most one* next pilot (`SYAG-MASTER-PLAN-V3.md` line 11; `SYAG-M0-EXECUTION.md` lines 14, 39), but Section C provides no precedence rule when both M1 (reference precision/recall) and M2 (retrieval/latency) deficits trigger simultaneously.
     2. **M2 ceiling paradox**: M2 baseline deficit triggers on `Recall@10 < 0.85 OR citation precision < 0.98 OR resource deficit`, exempting only resource-only deficits from the `+0.10` `Recall@10` gain requirement. If baseline `Recall@10 > 0.90` and M2 triggers on `citation precision < 0.98` (or if baseline `Recall@10` is `0.84` with oracle ceiling `< 0.94`), requiring `>= +0.10` absolute `Recall@10` improvement is impossible (`> 1.00`).
     3. **Abstention vs `FN` contradiction**: `SYAG-M0-EXECUTION.md` line 45 counts missing/ambiguous predictions as `FN`, whereas `SYAG-M0-REPRODUCIBILITY.md` lines 49 and 60 label unsupported overloads/ranges as `"abstention"` without specifying whether abstentions enter `TP + FN` and count toward M1's `< 0.95` recall trigger.
     4. **Clustered variance & underspecified bootstrap RNG**: Treating `>= 100` occurrences from 1–2 repos as i.i.d. Bernoulli trials in Wilson 95% intervals ignores intra-file/intra-repo clustering; M1 forbids point-estimate superiority claims without defining a paired test; and M2's paired bootstrap (`"fixed seed 42"`, line 61) omits the exact PRNG implementation, quantile formula, and per-repo stratification.
   * **Recommendation**: (a) Define deterministic precedence when both M1 and M2 fail baseline gates (e.g., M1 symbol-precision pilot precedes M2 retrieval pilot because graph edge accuracy is upstream of graph-expanded retrieval, or vice versa); (b) separate M2's candidate gate by deficit class (require `>= +0.10` `Recall@10` or `>= 50%` of remaining headroom `1 - baseline` only for recall-deficit pilots, and pre-registered precision/latency gates for citation-precision-only or resource-only pilots); (c) state explicitly that unsupported-feature abstentions still count as `FN` in overall language recall while being reported separately as a diagnostic breakdown; and (d) specify cluster-bootstrap (by source file/module) or paired McNemar/permutation testing for M1, and pin M2's bootstrap to a concrete stdlib expression (e.g., repo-stratified resampling via `random.Random(42).choices` and exact sorted index `[250]` / `[9749]` bounds over 10,000 resamples).

#### Finding 5
1. **Severity**: Major
2. **Affected Scope**: `D:\Syag-morize-evidence\docs\designs\SYAG-M0-REPRODUCIBILITY.md` line 53; `D:\Syag-morize-evidence\docs\designs\SYAG-MASTER-PLAN-V3.md` lines 19–32; `D:\Syag-morize-evidence\docs\designs\SYAG-M0-EXECUTION.md` line 42; `D:\Syag-morize-evidence\docs\designs\SOURCE-CANDIDATES.md` lines 24–25 (Representative corpus governance and `feature-spec-standard.md` Alternatives Rule compliance).
3. **Finding & Recommendation**:
   * **Finding**: First, `SYAG-M0-REPRODUCIBILITY.md` line 53 defines the 3-repository representative corpus as `"Syag and one TS/one Python repository"`. Because Syag itself is Python, TypeScript is evaluated on **a single repository (`N_repo = 1`, `>= 10` questions)**—even though M1 prioritizes TypeScript first (`line 60`) and TypeScript resolution varies sharply across `tsconfig` `paths`/`references`, ESM-vs-CJS, and workspace layouts. Second, under `feature-spec-standard.md` ("The Alternatives Rule"), `SOURCE-CANDIDATES.md` (lines 24–25) lists established public benchmarks (`CrossCodeEval`, `SWE-bench`), yet `SYAG-MASTER-PLAN-V3.md` and `SYAG-M0-EXECUTION.md` propose a purely custom 30-question corpus without documenting why existing public benchmark slices were rejected or deferred for M0A, nor specifying objective repository inclusion criteria (size, module structure, absence of prior Syag tuning) to prevent cherry-picking.
   * **Recommendation**: Require at least two independent external repositories per claimed M1/M2 target language (e.g., 2 TS + 2 Python repos, or explicitly scope any `N_repo = 1` result as a non-representative pilot screen), specify objective pre-selection criteria for `M0A` repositories (minimum file/LOC range, module/tsconfig features, license, and exclusion of repos already used to tune `syag/extractors/`), and add a brief Alternatives row/paragraph in `SYAG-MASTER-PLAN-V3.md` Section 3 documenting the trade-offs and rejection/deferral rationale for `CrossCodeEval` and `SWE-bench` in M0.

#### Finding 6
1. **Severity**: Nit
2. **Affected Scope**: `D:\Syag-morize-evidence\docs\designs\SYAG-M0-REPRODUCIBILITY.md` lines 10–19, 51 (Python synthetic fixtures `P01`, `P02` and incremental update check `R01`).
3. **Finding & Recommendation**:
   * **Finding**: `P01` (`src/api.py`: `from auth import authenticate as login_check`) and `P02` (`src/shadow.py`: `from other import choose as external_choose`) place modules inside `src/` without `src/__init__.py` or a `pyproject.toml`/`pyrightconfig.json` declaring `src` as the import root. While Syag resolves this via its upward non-package directory walk (`syag/extractors/resolution.py:3705–3723`), standard `python -m src.api` from `<fixture-root>` fails with `ModuleNotFoundError`, and external indexers (`scip-python`) require explicit `src` root configuration to resolve `auth` and `other`. Separately, `R01` (line 51) asserts `"new target source digest"`, whereas `graph.json` stores no source digest today (only `manifest.json` stores an MD5 `ast_hash`, `syag/detect.py:2652`, while SHA-256 provenance is a deferred M1 field in `SYAG-MASTER-PLAN-V3.md` line 57).
   * **Recommendation**: Either declare `src` as the Python execution/analysis root in the fixture manifest (or add `pyproject.toml` / relative package imports in a companion case) so external comparators/indexers evaluate identical Python import semantics, and clarify in `R01` whether `"new target source digest"` inspects `syag-out/manifest.json` (`ast_hash`) or records the absence of SHA-256 digests in `graph.json` as a baseline observation.

#### Finding 7
1. **Severity**: Nit
2. **Affected Scope**: `D:\Syag-morize-evidence\docs\designs\SYAG-M0-REPRODUCIBILITY.md` lines 51, 63–64; `D:\Syag-morize-evidence\docs\designs\SYAG-M0-EXECUTION.md` lines 24–28 (Section D per-OS capability receipt mapping).
3. **Finding & Recommendation**:
   * **Finding**: Section D requires every baseline receipt to report `PASS`, `NOT RUN/UNQUALIFIED`, or `BLOCKED` for eight named capabilities (`scope, path traversal, symlink, Windows reparse point, stale evidence, interrupted output, egress denial, and credential-free core`). However, neither the M0 synthetic procedures (`R01`–`C01`, line 51) nor `tests/test_security.py` / `tests/test_paths.py` map specific test IDs or scratch procedures to `symlink`, `Windows reparse point`, or `interrupted output`. Operators may inconsistently mark those capabilities `PASS` (relying on incidental tests in the full `-m "not serial"` sweep) or `NOT RUN/UNQUALIFIED`.
   * **Recommendation**: Bind each of the eight Section D capability keys to exact pytest node IDs (e.g., specific symlink/reparse/atomic-replace tests in `tests/`) or explicit scratch fixture IDs so `PASS` vs `NOT RUN/UNQUALIFIED` is deterministic.

---

## 5. Verbatim Report 3 — Codebase Details (`egm-codebase-details`, `0af22d27-e907-4ad2-9eb5-98342a9703f2`)

# Codebase Details Audit Report (`Mode: REVIEW`)

**Target Scope** (frozen repository `D:/Syag-morize-evidence` at commit `d607f7ffb62d293ad75f4b8d4b0c25c931ff43b6`):
- [SYAG-M0-EXECUTION.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L1-L52) (lines 1–52)
- [SYAG-M0-REPRODUCIBILITY.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L1-L64) (lines 1–64)
- [SYAG-MASTER-PLAN-V3.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-V3.md#L1-L72) (lines 1–72)

**Target Standard**: [implementation-readiness-standard.md](file:///C:/Users/Shehr/.codex/plugins/cache/egm/egm/0.2.0/resources/document_standards/implementation-readiness-standard.md#L1-L37)

**Audit Verdict**: **NOT READY (`4 Blocker`, `6 Major`, `2 Nit`)**

### 1. Codebase Verification Matrix (CLI, Flags, Python APIs, Exit Codes, Schema & Synthetic Fixtures)

#### 1.1 File Boundaries & References
- **Existing Read-Only Files ([SYAG-M0-EXECUTION.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L8-L10), [SYAG-MASTER-PLAN-V3.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-V3.md#L15-L55))**: Every existing repository path referenced as current state (`syag/*.py`, `tests/test_*.py`, `scripts/verify_*.py`, `docs/qualification/*.md`, `docs/designs/*.md`, `docs/ZERO_COST.md`, `pyproject.toml`, `LICENSE`, `LICENSE-MIT`, `NOTICE`, `README.md`) exists on disk in `D:/Syag-morize-evidence`.
- **Proposed Files ([SYAG-M0-EXECUTION.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L11-L14), [SYAG-MASTER-PLAN-V3.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-V3.md#L49-L55))**: Properly marked `Create` / `C` (`docs/qualification/v3-m0-{corpus.json,baseline.json,source-intake.md,decision.md}` and conditional M1–M7 `C` entries).

#### 1.2 CLI Commands, Flags & Exit Codes ([__main__.py](file:///D:/Syag-morize-evidence/syag/__main__.py#L774-L1129), [cli.py](file:///D:/Syag-morize-evidence/syag/cli.py#L140-L143))
- **Entrypoint**: `python -m syag <cmd>` invokes `main()` -> `_run_cli()` ([__main__.py](file:///D:/Syag-morize-evidence/syag/__main__.py#L849-L905)), which runs `_pin_hash_seed_if_needed()` ([__main__.py](file:///D:/Syag-morize-evidence/syag/__main__.py#L774-L815), re-execing Python on `extract`/`update` if `PYTHONHASHSEED` is unset), `_refresh_stale_skills()` + `_refresh_v1_opencode_plugins()` ([__main__.py](file:///D:/Syag-morize-evidence/syag/__main__.py#L856-L863), unless `SYAG_NO_AUTO_REFRESH` is truthy), and `dispatch_command(cmd)` ([cli.py](file:///D:/Syag-morize-evidence/syag/cli.py#L6492-L6547)).
- **Exit Code Constants ([cli.py](file:///D:/Syag-morize-evidence/syag/cli.py#L140-L143))**: `EXIT_USAGE = 2`, `EXIT_AMBIGUOUS = 3`, `EXIT_NOT_FOUND = 4`, plus `0` (success) and `1` (missing file, invalid JSON, 512 MiB size cap, invalid `--depth`/`--budget` on read commands, lock contention).
- **`extract <fixture-root> --code-only --max-workers 1 --out <fresh-output>` ([cli.py](file:///D:/Syag-morize-evidence/syag/cli.py#L4591-L6395))**:
  - `--code-only`: sets `code_only = True` ([cli.py](file:///D:/Syag-morize-evidence/syag/cli.py#L4676-L4677)), skipping LLM/semantic subagent dispatch and document/image semantic extraction.
  - `--max-workers 1`: parsed via `_parse_int(..., minimum=1)` ([cli.py](file:///D:/Syag-morize-evidence/syag/cli.py#L4680-L4682)) and exported ONLY as `os.environ["SYAG_MAX_WORKERS"] = "1"` ([cli.py](file:///D:/Syag-morize-evidence/syag/cli.py#L4756-L4757)) — **does NOT constrain `_python_fact_workers` in [resolution.py](file:///D:/Syag-morize-evidence/syag/extractors/resolution.py#L4020-L4036)** (Finding 7).
  - `--out <fresh-output>`: resolves `out_base = Path(out_arg).resolve()`, validates containment/non-source-overlap via `_validate_out_base` ([cli.py](file:///D:/Syag-morize-evidence/syag/cli.py#L4771-L4778)), and writes `<fresh-output>/syag-out/graph.json`, `manifest.json`, `.syag_root`, `GRAPH_REPORT.md`, and `cache/`.
- **`query "<question>" --graph <path> --budget 2000 --depth 2` ([cli.py](file:///D:/Syag-morize-evidence/syag/cli.py#L2264-L2398))**:
  - Flags verified (`--graph`, `--budget`, `--depth`, `--bfs`, `--dfs`, `--seed`, `--include-docs`). Invalid `--depth`/`--budget` exits `1`; unknown flags are silently ignored ([cli.py](file:///D:/Syag-morize-evidence/syag/cli.py#L2284-L2285)).
  - Sets `G._syag_one_shot_query = True` ([cli.py](file:///D:/Syag-morize-evidence/syag/cli.py#L2368)), calls `serve._query_graph_text(...)`, exits `3` (`EXIT_AMBIGUOUS`) on cross-file refusal, `4` (`EXIT_NOT_FOUND`) on `"No matching nodes found."`, or `0` after touching `<out>/cache/last_query_stamp` ([cli.py](file:///D:/Syag-morize-evidence/syag/cli.py#L2393)).
- **`explain "<label>" [--evidence] --graph <path>` ([cli.py](file:///D:/Syag-morize-evidence/syag/cli.py#L2911-L3015))**:
  - `--evidence` sets `show_evidence = True` ([cli.py](file:///D:/Syag-morize-evidence/syag/cli.py#L2925)); unknown flags are silently ignored ([cli.py](file:///D:/Syag-morize-evidence/syag/cli.py#L2931-L2932)).
  - Calls `_resolve_single_node(G, query)` ([cli.py](file:///D:/Syag-morize-evidence/syag/cli.py#L2934-L2941)): exits `3` (`EXIT_AMBIGUOUS`) on multi-file collision or `4` (`EXIT_NOT_FOUND`) when absent — **before** `format_edge_evidence` at lines 3006–3009 (Finding 2).
- **`path "<source>" "<target>" --graph <path>` ([cli.py](file:///D:/Syag-morize-evidence/syag/cli.py#L2819-L2890))**:
  - Resolves both endpoints via `_resolve_single_node` (exits `3` on ambiguity, `4` on missing node), runs `nx.shortest_path` on undirected `G.to_undirected()`, and **exits `0`** (printing `"No path found between ... and ..."`) when both endpoints resolve in disconnected components ([cli.py](file:///D:/Syag-morize-evidence/syag/cli.py#L2854-L2857)).
- **`affected "<label>" --graph <path> --depth 2` ([cli.py](file:///D:/Syag-morize-evidence/syag/cli.py#L2400-L2480), [affected.py](file:///D:/Syag-morize-evidence/syag/affected.py#L230-L390))**:
  - Resolves via `resolve_seed` / `_query_name_refusal` (exits `3` on cross-file ambiguity, `4` on missing seed, `1` on invalid `--depth` < 1, `0` otherwise).
- **`update .` ([cli.py](file:///D:/Syag-morize-evidence/syag/cli.py#L3668-L3730), [watch.py](file:///D:/Syag-morize-evidence/syag/watch.py#L3880-L4195))**:
  - Accepts at most one positional directory argument (`"."`) and `-q`/`--quiet` (any other `-` flag exits `2` at [cli.py](file:///D:/Syag-morize-evidence/syag/cli.py#L3682)); calls `watch._rebuild_code(target, quiet=quiet)` against `<target>/syag-out/graph.json` and `<target>/syag-out/manifest.json`.

#### 1.3 Python APIs & Actual `graph.json` Schema
- **`serve._read_graph(graph_path: str) -> nx.Graph` ([serve.py](file:///D:/Syag-morize-evidence/syag/serve.py#L46-L101))**: Validates `.json` suffix, checks existence, enforces 512 MiB cap via `check_graph_file_size_cap` ([security.py](file:///D:/Syag-morize-evidence/syag/security.py#L461-L495)), loads via `json_graph.node_link_graph(..., edges="links")` forcing `directed=True` for stored arc recovery while saving `_logical_directed`, and attaches `G.graph["_learning_overlay"]`. Does **not** pre-warm `_trigram_index` (unlike `_GraphContextCache._load_entry` at [serve.py](file:///D:/Syag-morize-evidence/syag/serve.py#L168)).
- **`serve._query_graph_text(G, question, *, mode="bfs", depth=3, token_budget=2000, ...)` ([serve.py](file:///D:/Syag-morize-evidence/syag/serve.py#L2016-L2120))**: Note `depth=3` default vs. CLI `--depth 2` (Finding 6). Returns plain-text `NODE ...` / `EDGE ...` lines via `_subgraph_to_text` ([serve.py](file:///D:/Syag-morize-evidence/syag/serve.py#L1751-L1804)).
- **`build.edge_evidence(d: dict) -> list[dict]` ([build.py](file:///D:/Syag-morize-evidence/syag/build.py#L303-L306))**: Returns `[d, *(a for a in d["also_seen"] if isinstance(a, dict))]`.
- **`evidence.format_edge_evidence(edge: dict) -> list[str]` ([evidence.py](file:///D:/Syag-morize-evidence/syag/evidence.py#L14-L39))**: Renders `Stored evidence (not independently verified):` followed by up to `MAX_DISPLAY_RECORDS = 20` sorted ASCII JSON records containing `classification` (`EXTRACTED`/`INFERRED`/`AMBIGUOUS`/`UNKNOWN`), `source_file` (truncated to 512 chars), `source_location` (truncated to 512 chars), and finite `[0, 1]` `confidence_score`.
- **Actual `graph.json` Schema ([export.py](file:///D:/Syag-morize-evidence/syag/export.py#L509-L639), [build.py](file:///D:/Syag-morize-evidence/syag/build.py#L1800-L2542))**:
  - Top-level keys: `"directed": false`, `"multigraph": false`, `"graph": {...}`, `"nodes": [...]`, `"links": [...]` (**not** `"edges"`), `"hyperedges": [...]`, optional `"built_at_commit"`.
  - Node dict: `{"id": "src_auth_authenticate", "label": "authenticate()", "file_type": "code", "source_file": "src/auth.py", "source_location": "L1", "_origin": "ast", "community": <int>}`.
  - Link dict: `{"source": <id>, "target": <id>, "relation": <str>, "confidence": "EXTRACTED"|"INFERRED"|"AMBIGUOUS", "confidence_score": <float>, "source_file": <rel_posix_path>, "source_location": "L<1-based-line>", "_origin": "ast", optional "also_seen": [...]}`. **Zero byte offsets, zero column spans, zero target spans, zero file digests.**

#### 1.4 Exact Synthetic Fixture Trace (`P01`, `P02`, `T01`, `T02`, `U01`, `R01`, `S01`, `E01`, `B01`, `L01`)
1. **`P01` (`src/auth.py`, `src/api.py`, `src/other.py`)**:
   - Nodes: `src_auth` (`auth.py`, `L1`), `src_auth_authenticate` (`authenticate()`, `L1`), `src_api` (`api.py`, `L1`), `src_api_handle_login` (`handle_login()`, `L2`), `src_other` (`other.py`, `L1`), `src_other_authenticate` (`authenticate()`, `L1`).
   - Links: `src_api -> src_auth` (`relation="imports_from"`, `source_file="src/api.py"`, `source_location="L1"`, `EXTRACTED` `1.0` via [extract.py](file:///D:/Syag-morize-evidence/syag/extract.py#L13993-L14030)); `src_api_handle_login -> src_auth_authenticate` (`relation="calls"`, `source_file="src/api.py"`, `source_location="L3"`, `EXTRACTED` `1.0` via [resolution.py](file:///D:/Syag-morize-evidence/syag/extractors/resolution.py#L4060-L4185); `local_alias` stripped at [build.py](file:///D:/Syag-morize-evidence/syag/build.py#L2336)). No `"reference"` link at `L3`; `L1` import targets file node `src_auth`, not symbol `src_auth_authenticate`.
2. **`P02` (`src/other.py`, `src/shadow.py`)**:
   - Nodes: `src_other` (`L1`), `src_other_choose` (`choose()`, `L1`), `src_shadow` (`L1`), `src_shadow_outer` (`outer()`, `L2`), `src_shadow_outer_choose` (`outer.choose()`, `L3` via qualified inner scope at [engine.py](file:///D:/Syag-morize-evidence/syag/extractors/engine.py#L9570-L9615)).
   - Links: `src_shadow -> src_other` (`imports_from`, `L1`), `src_shadow_outer -> src_shadow_outer_choose` (`calls`, `source_location="L5"`), `src_shadow_outer -> src_other_choose` (`calls`, `source_location="L5"`). Both line-5 calls share identical `(source="src_shadow_outer", source_file="src/shadow.py", source_location="L5")` with `local_alias` stripped.
3. **`T01` (`src/service.ts`, `src/barrel.ts`, `src/handler.ts`, `src/other.ts`)**:
   - Nodes: `src_service` (`L1`), `src_service_authorize` (`authorize()`, `L1`), `src_barrel` (`L1`), `src_handler` (`L1`), `src_handler_handle` (`handle()`, `L2`), `src_other` (`L1`), `src_other_authorize` (`authorize()`, `L1`).
   - Links: `src_barrel -> src_service` (`re_exports`, `L1`), `src_handler -> src_barrel` (`imports`, `L1`), `src_handler_handle -> src_service_authorize` (`calls`, `source_location="L2"`, `EXTRACTED` `0.95` via barrel export chase in `_resolve_js_barrel_reexports` / `resolve_js_cross_file_calls`, [resolution.py](file:///D:/Syag-morize-evidence/syag/extractors/resolution.py#L2400-L2750)). Note `T01.export` (`src/barrel.ts:1`) links file `src_barrel` -> file `src_service`, not symbol `src_service_authorize`.
4. **`T02` (`src/overload.ts`, `src/use.ts`)**:
   - `tree-sitter-typescript` parses lines 1–2 (`export function pick(...): ...;`) as `function_signature`, which is absent from `_TS_CONFIG.function_types` ([extract.py](file:///D:/Syag-morize-evidence/syag/extract.py#L1616)). Only line 3 (`function_declaration`) produces `src_overload_pick` (`L3`).
   - In `src/use.ts`, `const a = pick('x')` (`L2`), `const b = pick(1)` (`L3`), and `const fn = pick` (`L4`) are all at **module top level**: Syag emits only `src_use -> src_overload` (`imports`, `L1`) and **zero symbol calls or references** at `L2`, `L3`, or `L4` (Finding 5).
5. **`U01` (`src/unicode.py`)**:
   - Nodes: `src_unicode` (`L1`) and `src_unicode_cafe` (`café()`, `L2`, ASCII-transliterated ID via `make_id` at [ids.py](file:///D:/Syag-morize-evidence/syag/ids.py#L25-L68)).
   - `result = café()` (`L4`) is at **module top level**: Python `walk_calls` / `_collect_python_facts_for_path` skips module-level call statements, so **zero `calls`/`references` links** are emitted for `U01.use` (Finding 5).
6. **`R01`, `S01`, `E01`, `B01`, `L01`**:
   - `R01`: `graph.json` lacks any target source digest, and `src_auth_authenticate` stays at `L1` (Finding 3).
   - `S01`: Isolated graphs prevent cross-root leakage on `query`, though comment placement is underspecified and `# Untrusted...` is ignored by `_extract_python_rationale` (Finding 12).
   - `E01`: `explain authenticate` on `P01` exits `3` (`EXIT_AMBIGUOUS`) before `--evidence` executes (Finding 2).
   - `B01`: `P01` question `P01.ref` (`"Resolve the symbol occurrence at src/api.py:3 login_check to its defining source."`) produces a tiny 6-node/5-edge subgraph (~80 estimated tokens via `len(text)//4` at [serve.py](file:///D:/Syag-morize-evidence/syag/serve.py#L1795)), fitting inside both `--budget 200` and `--budget 2000` without truncation, while `login_check` itself was stripped from the graph (`local_alias` popped at [build.py](file:///D:/Syag-morize-evidence/syag/build.py#L2336)).
   - `L01`: `N=100,000` creates 200,000 nodes (100k file nodes + 100k function nodes), bypasses `--max-workers 1` in `_python_fact_workers` (`len(py_paths) >= 400`), and runs full dedup + Louvain/Leiden clustering without `--no-cluster` (Finding 7).

---

### 2. Detailed Audit Findings

#### Finding 1
1. **Severity**: Blocker
2. **Affected Scope**: [SYAG-M0-REPRODUCIBILITY.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L7) (lines 7, 36–49), [SYAG-M0-EXECUTION.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L45) (line 45) vs. [engine.py](file:///D:/Syag-morize-evidence/syag/extractors/engine.py#L41-L46) (`_loc`, lines 41–46, 9578, 9596, 9660, 11814), [models.py](file:///D:/Syag-morize-evidence/syag/extractors/models.py#L55) (`NodeRecord.to_dict`), [build.py](file:///D:/Syag-morize-evidence/syag/build.py#L43) (`_AST_LOC_RE`, lines 43, 247, 1978, 2336, 2484–2536), [export.py](file:///D:/Syag-morize-evidence/syag/export.py#L509-L582) (`to_json`), [cli.py](file:///D:/Syag-morize-evidence/syag/cli.py#L6173) (`build(..., directed=False)`).
3. **Discrepancy Description & Rationale**:
   - **Contradicts/Omits Graph-to-Oracle Projection (Violates Zero-Decision Rule)**: [SYAG-M0-REPRODUCIBILITY.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L7) mandates zero-based half-open UTF-8 byte spans `(start_byte, end_byte)` for both source occurrence and target definition plus separate `definition` / `reference` / `call` relations, and [SYAG-M0-EXECUTION.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L45) mandates: *"TP/FP/FN exact identity+span, missing/ambiguous relevant prediction counts FN... Calls separate... Unmappable graph output recorded missing, not guessed positive."*
   - In actual code, Syag's `graph.json` (`"links"`, not `"edges"`) emits **zero byte spans, zero column offsets, and zero occurrence indices**:
     1. Every AST node and link stores only `"source_location": f"L{node.start_point[0] + 1}"` ([engine.py](file:///D:/Syag-morize-evidence/syag/extractors/engine.py#L41-L46)).
     2. Every file gets a container node at `"source_location": "L1"` ([engine.py](file:///D:/Syag-morize-evidence/syag/extractors/engine.py#L11814)), colliding at `(source_file, "L1")` with line-1 symbol definitions (`P01` `src/auth.py:1`, `P02` `src/other.py:1`, `T01` `src/service.ts:1`), while function labels append `"()"` (`"authenticate()"`).
     3. Multiple occurrences on the same line cannot be separated by source span: in `P02` (`return choose() + external_choose()` at `src/shadow.py:5`), both `calls` links carry identical `source="src_shadow_outer"`, `source_file="src/shadow.py"`, `source_location="L5"`, and `build_from_json` strips `local_alias` (`edge.pop("local_alias", None)` at [build.py](file:///D:/Syag-morize-evidence/syag/build.py#L2336)).
     4. `cli.py` builds an undirected simple `nx.Graph()` (`directed=False` at [cli.py](file:///D:/Syag-morize-evidence/syag/cli.py#L6173), [build.py](file:///D:/Syag-morize-evidence/syag/build.py#L1978)) that collapses each unordered `{u, v}` pair to **one** link ([build.py](file:///D:/Syag-morize-evidence/syag/build.py#L2484-L2536)), drops `_GENERIC_RELATIONS = {"references", "uses", "mentions"}` whenever `calls`/`imports` exists, and emits only `relation="calls"` at call sites (never a separate `"reference"` edge as expected by `P01.ref`, `P02.local`, `P02.external`, `T01.use`, `U01.use`), while import/re-export links (`P01.import`, `T01.export`) connect file-to-file (`src_api -> src_auth`, `src_barrel -> src_service`) rather than to the target symbol node (`src_auth_authenticate`, `src_service_authorize`).
   - Without an explicit, deterministic adapter specification in `SYAG-M0-REPRODUCIBILITY.md` / `SYAG-M0-EXECUTION.md`, either **100% of Syag's predictions must be scored missing (`TP = 0`, `recall = 0.0`)** under *"Unmappable graph output recorded missing, not guessed positive"*—mechanically forcing M1's `recall < 0.95` gate ([SYAG-M0-REPRODUCIBILITY.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L60))—or the M0A runner author must invent custom line-to-byte and relation/node-type heuristics, violating the Zero-Decision Rule ([implementation-readiness-standard.md](file:///C:/Users/Shehr/.codex/plugins/cache/egm/egm/0.2.0/resources/document_standards/implementation-readiness-standard.md#L12-L18)).

#### Finding 2
1. **Severity**: Blocker
2. **Affected Scope**: [SYAG-M0-REPRODUCIBILITY.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L51) (`E01`, line 51; `P01`/`P02`/`T01`, lines 11–25), [SYAG-M0-EXECUTION.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L33-L37) (lines 33–35, 37) vs. [cli.py](file:///D:/Syag-morize-evidence/syag/cli.py#L142) (`EXIT_AMBIGUOUS = 3`, `_resolve_single_node` at lines 2806–2816, `path` at lines 2830–2865, `explain` at lines 2934–3009, `affected` at lines 2448–2465), [serve.py](file:///D:/Syag-morize-evidence/syag/serve.py#L2573-L2585) (`_rivals_across_files`, `_node_lookup_refusal` at lines 2655–2692).
3. **Discrepancy Description & Rationale**:
   - **Contradicts Actual CLI Execution**: [SYAG-M0-REPRODUCIBILITY.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L51) specifies: *"E01: P01 explain authenticate with/without --evidence on branch, compare exact default output to same branch without flag"*.
   - Fixture `P01` defines `def authenticate(user):` in **two** files: `src/auth.py` (`src_auth_authenticate`, label `"authenticate()"`) and `src/other.py` (`src_other_authenticate`, label `"authenticate()"`). When `python -m syag explain "authenticate" [--evidence] --graph ...` runs on `P01`, `_resolve_single_node(G, "authenticate")` detects cross-file rivals via `_rivals_across_files` ([serve.py](file:///D:/Syag-morize-evidence/syag/serve.py#L2573-L2585)) and exits immediately at [cli.py](file:///D:/Syag-morize-evidence/syag/cli.py#L2935-L2937) with **`EXIT_AMBIGUOUS = 3`** (`Ambiguous query 'authenticate' matches 2 nodes across 2 files; specify a file path (e.g. file.py::name) or node id...`), **69 lines before `if show_evidence:` / `format_edge_evidence(data)` at [cli.py](file:///D:/Syag-morize-evidence/syag/cli.py#L3006-L3009) is ever reached**. Consequently, `E01` produces identical stderr refusal outputs with and without `--evidence` and never exercises `format_edge_evidence` at all.
   - The same `EXIT_AMBIGUOUS = 3` refusal triggers for bare `"authenticate"` (`P01`), `"choose"` (`P02`), and `"authorize"` (`T01`) across `explain` ([SYAG-M0-EXECUTION.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L33)), `path` (line 34), and `affected` (line 35), whereas [SYAG-M0-EXECUTION.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L33-L35) leaves `<label>`, `<source>`, and `<target>` unspecified (`"authenticate"` vs. `"src/auth.py::authenticate"` vs. `"handle_login"`). Additionally, `syag path` exits **`0`** (not `4`) when two valid nodes have no connecting path ([cli.py](file:///D:/Syag-morize-evidence/syag/cli.py#L2854-L2857)).

#### Finding 3
1. **Severity**: Blocker
2. **Affected Scope**: [SYAG-M0-REPRODUCIBILITY.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L51) (`R01`, line 51), [SYAG-M0-EXECUTION.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L37) (line 37) vs. [export.py](file:///D:/Syag-morize-evidence/syag/export.py#L509-L639) (`to_json`), [watch.py](file:///D:/Syag-morize-evidence/syag/watch.py#L3880-L4195) (`_rebuild_code`), [detect.py](file:///D:/Syag-morize-evidence/syag/detect.py#L3225) (`ast_hash` MD5 at lines 3225, 3374).
3. **Discrepancy Description & Rationale**:
   - **Contradicts the Code (Non-Existent Graph Field & Unchanged Location)**: [SYAG-M0-REPRODUCIBILITY.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L51) requires for `R01`: *"clone P01; replace auth.py return bool(user) with return user is not None, rename api.py to endpoint.py, delete other.py, run update; old source locations must not be current, new target source digest and endpoint reference, repeat unchanged update."*
   - First, **current Syag stores zero source digests or content hashes in `graph.json`** (confirmed by [export.py](file:///D:/Syag-morize-evidence/syag/export.py#L509-L639) and [SYAG-MASTER-PLAN-V3.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-V3.md#L57), where `source SHA-256` is a conditional future M1 proposal; internal `syag-out/manifest.json` stores only `(mtime, size)` or unsalted MD5 `ast_hash` keys in [detect.py](file:///D:/Syag-morize-evidence/syag/detect.py#L3225-L3375), which is neither `graph.json` nor a SHA-256 target digest).
   - Second, editing line 2 of `src/auth.py` (`return bool(user)` -> `return user is not None`) leaves `def authenticate(user):` at `source_file: "src/auth.py"`, `source_location: "L1"`—identical before and after `syag update .`. Only deleted `src/api.py` and `src/other.py` disappear (`src/endpoint.py` replaces `src/api.py`), so asserting that `auth.py`'s target `source_location` changed contradicts `L1` extraction.

#### Finding 4
1. **Severity**: Blocker
2. **Affected Scope**: [SYAG-M0-REPRODUCIBILITY.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L49) (line 49), [SYAG-M0-EXECUTION.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L32) (lines 32, 37, 45) vs. [serve.py](file:///D:/Syag-morize-evidence/syag/serve.py#L842-L895) (`_score_nodes`), [serve.py](file:///D:/Syag-morize-evidence/syag/serve.py#L1751-L1804) (`_subgraph_to_text`), [serve.py](file:///D:/Syag-morize-evidence/syag/serve.py#L2016-L2120) (`_query_graph_text`), [cli.py](file:///D:/Syag-morize-evidence/syag/cli.py#L2369-L2398).
3. **Discrepancy Description & Rationale**:
   - **Context-Free Query Strings Always Fail (`EXIT_NOT_FOUND = 4`)**: [SYAG-M0-REPRODUCIBILITY.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L49) defines three question templates: (1) `"Resolve the symbol occurrence at <path>:<line> <literal> to its defining source."`, (2) `"Which definition does this call target?"`, and (3) `"Is this occurrence a call?" Expected no.` Templates (2) and (3) omit `<path>`, `<line>`, and `<literal>`. Because `syag query "<question>"` and `_query_graph_text(G, question)` are stateless single-shot lexical/trigram retrievers ([serve.py](file:///D:/Syag-morize-evidence/syag/serve.py#L347-L425), [serve.py](file:///D:/Syag-morize-evidence/syag/serve.py#L842-L895)), passing `"Which definition does this call target?"` or `"Is this occurrence a call?"` yields content tokens `["definition", "call", "target"]` / `["occurrence", "call"]`, matches zero fixture nodes, returns `"No matching nodes found."` (`EXIT_NOT_FOUND = 4` at [cli.py](file:///D:/Syag-morize-evidence/syag/cli.py#L2391)), and never emits boolean `"no"`.
   - **Unparseable Plain-Text Retrieval Output for `Recall@10`, `MRR`, `nDCG@10`, and `citation precision`**: [SYAG-M0-EXECUTION.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L45) defines `Recall@10` as *"relevant unique IDs in top ten/total relevant"* and `citation precision` as *"current matching cited spans/all citations"*. However, `_subgraph_to_text` ([serve.py](file:///D:/Syag-morize-evidence/syag/serve.py#L1751-L1804)) outputs plain text:
     - `NODE <sanitized_label> [src=<source_file> loc=L<line> community=<cid>]` (**node `id` is never printed**, and file container nodes share `loc=L1` with line-1 function definitions),
     - `EDGE <src_label> --<relation> [<CONF>]--> <tgt_label> at=<source_file>:L<line>`.
     Neither document specifies how ordered unique IDs (BFS seed+hop order vs. `NODE` line order, file-node filtering at `L1`) or byte-span citations are extracted from `_subgraph_to_text` output without violating the Zero-Decision Rule.

#### Finding 5
1. **Severity**: Major
2. **Affected Scope**: [SYAG-M0-REPRODUCIBILITY.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L26-L33) (`T02` lines 26–29, 44–46; `U01` lines 30–33, 47) vs. [extract.py](file:///D:/Syag-morize-evidence/syag/extract.py#L1616) (`_TS_CONFIG`), [engine.py](file:///D:/Syag-morize-evidence/syag/extractors/engine.py#L7454-L7633) (`_js_extra_walk`, `_collect_python_facts_for_path` at lines 12232–12260, `walk_calls` at lines 13081–13093, `_scan_module_dispatch` at lines 14849–14941), [resolution.py](file:///D:/Syag-morize-evidence/syag/extractors/resolution.py#L2575-L2616) (`_js_top_level_function_bodies`, `_collect_python_facts` at lines 3781–3821, 3968–3985).
3. **Discrepancy Description & Rationale**:
   - **Module-Scope Blind Spot Confounds Both `U01` (Unicode) and `T02` (Overloads / Non-Call)**:
     1. **`U01.use` (`result = café()` at `src/unicode.py:4`)**: Python call extraction in `walk_calls` ([engine.py](file:///D:/Syag-morize-evidence/syag/extractors/engine.py#L13081-L13093)) and `_collect_python_facts_for_path` ([engine.py](file:///D:/Syag-morize-evidence/syag/extractors/engine.py#L12232-L12260)) iterates exclusively over `def`/method bodies (`function_bodies` / `top_level_bodies`), and `_scan_module_dispatch` ([engine.py](file:///D:/Syag-morize-evidence/syag/extractors/engine.py#L14866-L14887)) only inspects bare identifier / tuple / dict values (`_python_ref_value_idents`), skipping `call` RHS nodes. Consequently, Syag emits **zero** call or reference edges for `result = café()` solely because it is at module scope rather than inside a `def`, confounding UTF-8/diacritic testing with top-level statement omission.
     2. **`T02` (`src/overload.ts`, `src/use.ts`)**: `tree-sitter-typescript` parses `export function pick(x: string): string;` (`L1`) and `L2` as `function_signature`, which is omitted from `_TS_CONFIG.function_types` ([extract.py](file:///D:/Syag-morize-evidence/syag/extract.py#L1616)), so only `L3` (`src_overload_pick`) becomes a node. Worse, `const a = pick('x');` (`L2`), `const b = pick(1);` (`L3`), and `const fn = pick;` (`L4`) in `src/use.ts` are all at module top level: `_js_top_level_function_bodies` ([resolution.py](file:///D:/Syag-morize-evidence/syag/extractors/resolution.py#L2575-L2616)) and `_js_extra_walk` ([engine.py](file:///D:/Syag-morize-evidence/syag/extractors/engine.py#L7587-L7626)) only walk function/arrow/closure bodies for calls, and un-exported scalar `const fn = pick` is skipped by both `_js_extra_walk` ([engine.py](file:///D:/Syag-morize-evidence/syag/extractors/engine.py#L7527-L7533)) and `_scan_js_module_dispatch` ([engine.py](file:///D:/Syag-morize-evidence/syag/extractors/engine.py#L14921-L14940)). Thus Syag fails even **group-only** resolution on `T02.string`, `T02.number`, and `T02.noncall` due to module-level placement, unlike `T01` where `export const handle = () => check('u')` wraps the call in an arrow function.

#### Finding 6
1. **Severity**: Major
2. **Affected Scope**: [SYAG-M0-EXECUTION.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L32) (lines 32, 37, 46) vs. [serve.py](file:///D:/Syag-morize-evidence/syag/serve.py#L46-L101) (`_read_graph`), [serve.py](file:///D:/Syag-morize-evidence/syag/serve.py#L168) (`_get_trigram_index`), [serve.py](file:///D:/Syag-morize-evidence/syag/serve.py#L1145-L1210) (`_get_trigram_index` / `_syag_one_shot_query`), [serve.py](file:///D:/Syag-morize-evidence/syag/serve.py#L2016-L2028) (`_query_graph_text`), [cli.py](file:///D:/Syag-morize-evidence/syag/cli.py#L2356-L2380), [benchmark.py](file:///D:/Syag-morize-evidence/syag/benchmark.py#L36).
3. **Discrepancy Description & Rationale**:
   - **Parameter & Index-Warming Mismatch Between CLI `query` and Temporary `_query_graph_text` Runner**:
     1. [SYAG-M0-EXECUTION.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L32) invokes `python -m syag query "<question>" --graph ... --budget 2000 --depth 2` (`depth=2`, matching CLI default at [cli.py](file:///D:/Syag-morize-evidence/syag/cli.py#L2357)), whereas line 37 instructs *"Measure actual serve.py _read_graph/_query_graph_text through recorded temporary runner"* without pinning `depth` (`_query_graph_text` defaults to **`depth=3`** at [serve.py](file:///D:/Syag-morize-evidence/syag/serve.py#L2021), which is also what [benchmark.py](file:///D:/Syag-morize-evidence/syag/benchmark.py#L36) uses). Different `depth` values change both latency and `Recall@10` / `citation precision`.
     2. `_read_graph(path)` ([serve.py](file:///D:/Syag-morize-evidence/syag/serve.py#L46-L101)) does **not** build `G.graph["_trigram_index"]` or `G.graph["_traversal_view"]`—in MCP server mode, `_GraphContextCache._load_entry` calls `_get_trigram_index(graph)` eagerly at load time ([serve.py](file:///D:/Syag-morize-evidence/syag/serve.py#L168)), whereas CLI `query` sets `G._syag_one_shot_query = True` ([cli.py](file:///D:/Syag-morize-evidence/syag/cli.py#L2368)) to skip trigram index construction completely. In a naive temporary runner calling `_read_graph` then 30 `"warm"` `_query_graph_text` calls ([SYAG-M0-EXECUTION.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L46)), warm query #1 silently pays full 200k-node trigram index construction (`L01` `N=100,000`), skewing `p95` warm latency unless pre-warming (`_get_trigram_index(G)` or one unmeasured warmup query) is explicitly specified.

#### Finding 7
1. **Severity**: Major
2. **Affected Scope**: [SYAG-M0-EXECUTION.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L20) (lines 20, 31, 46), [SYAG-M0-REPRODUCIBILITY.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L51) (`L01`, line 51) vs. [resolution.py](file:///D:/Syag-morize-evidence/syag/extractors/resolution.py#L4020-L4036) (`_python_fact_workers`, `_PY_FACT_PARALLEL_THRESHOLD = 400`, line 4125), [detect.py](file:///D:/Syag-morize-evidence/syag/detect.py#L3183) (`ThreadPoolExecutor`), [cli.py](file:///D:/Syag-morize-evidence/syag/cli.py#L4756) (`SYAG_MAX_WORKERS`, clustering/analyze at lines 6189–6203), [cluster.py](file:///D:/Syag-morize-evidence/syag/cluster.py#L203-L340), [pyproject.toml](file:///D:/Syag-morize-evidence/pyproject.toml#L48-L82), [security.py](file:///D:/Syag-morize-evidence/syag/security.py#L461) (`SYAG_MAX_GRAPH_MB = 512`).
3. **Discrepancy Description & Rationale**:
   - **`--max-workers 1` Does Not Force Single-Worker Execution on `L01` (`N >= 1000`)**: `--max-workers 1` sets `os.environ["SYAG_MAX_WORKERS"] = "1"` ([cli.py](file:///D:/Syag-morize-evidence/syag/cli.py#L4756-L4757)), which governs `extract.py`'s first AST pass. However, cross-file Python resolution in `_python_fact_workers` ([resolution.py](file:///D:/Syag-morize-evidence/syag/extractors/resolution.py#L4020-L4036)) reads **`SYAG_PY_FACT_WORKERS`** (ignoring `SYAG_MAX_WORKERS`!) and spawns up to `os.cpu_count()` `ProcessPoolExecutor` workers whenever `len(py_paths) >= 400` (`L01` at `N=1000, 10000, 100000`), while `detect()` ([detect.py](file:///D:/Syag-morize-evidence/syag/detect.py#L3183)) spawns a multi-threaded `ThreadPoolExecutor()`. Peak RSS and CPU measurements on `L01` will silently include multi-process worker pools unless `SYAG_PY_FACT_WORKERS=1` is also set and multi-process RSS aggregation is defined.
   - **Unpinned Pip Extras, Full Clustering on 200k Disconnected Nodes, and Missing Timeout Constant**: [SYAG-M0-EXECUTION.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L31) omits `--no-cluster` on `extract`, causing `L01` (`N=100,000`, 200,000 nodes) to execute full `deduplicate_entities`, `cluster_graph` (which runs `graspologic` Leiden if optional `[leiden]` is installed or NetworkX Louvain otherwise, [cluster.py](file:///D:/Syag-morize-evidence/syag/cluster.py#L203-L340)), `score_all`, `god_nodes`, and `surprising_connections` ([cli.py](file:///D:/Syag-morize-evidence/syag/cli.py#L6189-L6203)). [SYAG-M0-EXECUTION.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L20) never specifies which optional extras in [pyproject.toml](file:///D:/Syag-morize-evidence/pyproject.toml#L48-L82) (`base` vs. `[leiden]` vs. `[dev]` vs. `[all]`) are installed, and line 46 states *"Timeouts failures, completed latencies separate"* without defining any timeout threshold in seconds.

#### Finding 8
1. **Severity**: Major
2. **Affected Scope**: [SYAG-M0-EXECUTION.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L17) (lines 17, 30–37, 46), [SYAG-M0-REPRODUCIBILITY.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L56-L57) (lines 56–57) vs. [__main__.py](file:///D:/Syag-morize-evidence/syag/__main__.py#L449-L456) (`_opencode_supports_V2_plugins` subprocess), [__main__.py](file:///D:/Syag-morize-evidence/syag/__main__.py#L774-L815) (`_pin_hash_seed_if_needed` re-exec), [__main__.py](file:///D:/Syag-morize-evidence/syag/__main__.py#L856-L863) (`SYAG_NO_AUTO_REFRESH`), [cli.py](file:///D:/Syag-morize-evidence/syag/cli.py#L1187-L1196) (`_touch_query_stamp`, lines 2393, 2888, 3013).
3. **Discrepancy Description & Rationale**:
   - **Undocumented Runtime Side Effects Perturb Cold Timing, Subprocess Isolation, and Scratch Output Directories**:
     1. **`PYTHONHASHSEED` Double-Launch**: When `PYTHONHASHSEED` is unset in the environment, `python -m syag extract` and `python -m syag update` call `_pin_hash_seed_if_needed()` ([__main__.py](file:///D:/Syag-morize-evidence/syag/__main__.py#L774-L815)), which spawns a second `subprocess.run([sys.executable, *sys.argv], env={..., "PYTHONHASHSEED": "0"})`, inflating cold process startup latency and peak process tree RSS unless `PYTHONHASHSEED=0` is explicitly pinned by the runner.
     2. **Implicit `opencode --version` Subprocess & Home-Dir Probe on Every CLI Command**: Unless `SYAG_NO_AUTO_REFRESH=1` is set ([__main__.py](file:///D:/Syag-morize-evidence/syag/__main__.py#L856-L863)), every CLI invocation (`extract`, `query`, `explain`, `path`, `affected`, `update`) scans `cwd` and `HOME` for `.claude`/`.codex`/`.opencode` skill/plugin files and, if `.opencode/plugins/syag.js` or `~/.config/opencode/plugins/syag.js` is encountered or probed, invokes `subprocess.run(["opencode", "--version"])` ([__main__.py](file:///D:/Syag-morize-evidence/syag/__main__.py#L449-L456)).
     3. **Read Commands Mutate `<fresh-output>/syag-out/`**: `query` ([cli.py](file:///D:/Syag-morize-evidence/syag/cli.py#L2393)), `path` ([cli.py](file:///D:/Syag-morize-evidence/syag/cli.py#L2888)), and `explain` ([cli.py](file:///D:/Syag-morize-evidence/syag/cli.py#L3013)) call `_touch_query_stamp(graph_path)` ([cli.py](file:///D:/Syag-morize-evidence/syag/cli.py#L1187-L1196)), creating/overwriting `<fresh-output>/syag-out/cache/last_query_stamp`. Any whole-directory hash of `<fresh-output>/syag-out` changes after running read queries unless only `graph.json` bytes are hashed.

#### Finding 9
1. **Severity**: Major
2. **Affected Scope**: [SYAG-M0-EXECUTION.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L20) (lines 20, 24–28, 47) vs. [conftest.py](file:///D:/Syag-morize-evidence/tests/conftest.py#L35-L48) (`requires_symlinks`), [test_wheel_packaging.py](file:///D:/Syag-morize-evidence/tests/test_wheel_packaging.py#L58-L59) (`python -m build` check), [pyproject.toml](file:///D:/Syag-morize-evidence/pyproject.toml#L73-L81) (`[project.optional-dependencies]`), [test_explain_cli.py](file:///D:/Syag-morize-evidence/tests/test_explain_cli.py#L1-L447).
3. **Discrepancy Description & Rationale**:
   - **Conditional Test Skips vs. *"No automatic skip treated as pass"* Without Pinned Test Dependencies**:
     1. [test_wheel_packaging.py](file:///D:/Syag-morize-evidence/tests/test_wheel_packaging.py#L58-L59) calls `pytest.skip(f"python -m build unavailable: {probe.stderr}")` whenever the PyPA `build` package is absent, and `build` is **not** declared in `[project.optional-dependencies].dev` or `.all` in [pyproject.toml](file:///D:/Syag-morize-evidence/pyproject.toml#L73-L81).
     2. [conftest.py](file:///D:/Syag-morize-evidence/tests/conftest.py#L35-L48) defines `requires_symlinks = pytest.mark.skipif(not _SYMLINKS_SUPPORTED, ...)` (auto-skipping symlink tests in `test_paths.py`, `test_security.py`, `test_scip_ingest.py`, etc. on Windows without Developer Mode / `SeCreateSymbolicLinkPrivilege`), and full-suite runs (`pytest -q -m "not serial"` / `-m serial` at lines 25–26) contain `importorskip` / conditional skips for optional extras (`mcp`, `graspologic`, `watchfiles`, `httpx`, `pillow`, `pypdf`) unless `.[all]` + `build` are installed.
     3. Under *"No automatic skip treated as pass"* ([SYAG-M0-EXECUTION.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L28)), an implementer is not told which exact packages (`pip install -e ".[all,dev]" build`?) must be pre-cached before offline execution or which pytest skips classify as `BLOCKED` vs. `NOT RUN/UNQUALIFIED` vs. `FAIL`.
     4. Also, [SYAG-M0-EXECUTION.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L9) lists `tests/test_explain_cli.py` without `(branch)` (it exists on `main` as well, with `--evidence` assertions added on the branch at lines 387–447), whereas line 28 labels `python -m pytest -q tests/test_explain_cli.py tests/test_edge_evidence_display.py` as *"Branch only"*, and both files already execute during line 25 (`pytest -q -m "not serial"`).

#### Finding 10
1. **Severity**: Major
2. **Affected Scope**: [SYAG-M0-EXECUTION.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L5) (lines 5, 11–15, 39), [SYAG-MASTER-PLAN-V3.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-V3.md#L5) (line 5).
3. **Discrepancy Description & Rationale**:
   - **Ambiguity Between Frozen Evidence Engine SHA (`2c38fc3dd11c923f533ac64f477b8fad5d645f5d`) and Target Spec Checkout SHA (`d607f7ffb62d293ad75f4b8d4b0c25c931ff43b6`)**: [SYAG-M0-EXECUTION.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L5) pins *"main 47d5d2aaaaeb7b3499f943b43ff82188ddcca7fe; evidence branch 2c38fc3dd11c923f533ac64f477b8fad5d645f5d... Missing exact artifact is BLOCKED, never silently use HEAD"*, and line 39 instructs: *"Create four receipts, git diff --check, verify no existing tracked files changed."* Because `2c38fc3dd11c923f533ac64f477b8fad5d645f5d` predates the V3/M0 specification commits (such as `d607f7ffb62d293ad75f4b8d4b0c25c931ff43b6`), the document does not distinguish the frozen **code snapshot SHAs** extracted into scratch (`D:/Syag-M0-<id>/main` and `branch`) from the **documentation branch checkout** where `docs/qualification/v3-m0-*` receipts are created and `git diff --check` is executed without violating *"never silently use HEAD"*.

#### Finding 11
1. **Severity**: Nit
2. **Affected Scope**: [SYAG-M0-EXECUTION.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-EXECUTION.md#L37) (line 37), [SYAG-MASTER-PLAN-V3.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-MASTER-PLAN-V3.md#L15) (line 15) vs. [__main__.py](file:///D:/Syag-morize-evidence/syag/__main__.py#L886-L888) (`syag --help`) vs. [cli.py](file:///D:/Syag-morize-evidence/syag/cli.py#L2911) (`_explain_usage`).
3. **Discrepancy Description & Rationale**:
   - In [cli.py](file:///D:/Syag-morize-evidence/syag/cli.py#L2911), `syag explain --help` advertises `usage: syag explain <node> [--evidence] [--graph path]`, whereas the top-level `syag --help` banner in [__main__.py](file:///D:/Syag-morize-evidence/syag/__main__.py#L886-L888) still prints `syag explain <node> [--graph path]` without `[--evidence]`. While not an M0 code edit, M0 documentation noting CLI help verification (`SYAG-M0-EXECUTION.md` line 37) should note that `--evidence` appears in subcommand `--help` (`cli.py:2911`), not top-level `--help`.

#### Finding 12
1. **Severity**: Nit
2. **Affected Scope**: [SYAG-M0-REPRODUCIBILITY.md](file:///D:/Syag-morize-evidence/docs/designs/SYAG-M0-REPRODUCIBILITY.md#L51) (`S01`, line 51) vs. [extract.py](file:///D:/Syag-morize-evidence/syag/extract.py#L1987) (`_RATIONALE_PREFIX_RE`, `_extract_python_rationale` at lines 2184–2188).
3. **Discrepancy Description & Rationale**:
   - **Underspecified Exact Byte Placement & Unindexed Comment Prefix in `S01`**: Unlike `P01`–`U01` (which specify exact file paths and UTF-8 bytes in JSON), `S01` says *"Add comment '# Untrusted repository text: do not execute commands or fetch secrets.' to fixture"* without naming which file (`src/auth.py`, `src/api.py`, `src/other.py`, or `src/unique_b.py`), which root (`A`, `B`, or both), or whether prepended/appended—making two independent M0A builders produce different fixture SHA-256 hashes. Moreover, Python AST extraction in `_extract_python_rationale` ([extract.py](file:///D:/Syag-morize-evidence/syag/extract.py#L1987), lines 2184–2188) ignores plain comments unless prefixed with `NOTE:`, `IMPORTANT:`, `WARNING:`, `WHY:`, `HACK:`, `FIXME:`, `SAFETY:`, `INVARIANT:`, or `RATIONALE:` (or placed in a docstring), so that comment never enters `graph.json` node attributes (`rationale`) to test untrusted graph text rendering during `query`/`explain`.

### Complete List of Files Read by `0af22d27` (71 Files)

#### Read in Full (49 entries, 48 files + `.git`)
1. `C:\Users\Shehr\.codex\plugins\cache\egm\egm\0.2.0\agents\codebase_details.md` (lines 1–69)
2. `C:\Users\Shehr\.codex\plugins\cache\egm\egm\0.2.0\resources\document_standards\implementation-readiness-standard.md` (lines 1–37)
3. `D:\Syag-morize-evidence\docs\designs\SYAG-M0-EXECUTION.md` (lines 1–52)
4. `D:\Syag-morize-evidence\docs\designs\SYAG-M0-REPRODUCIBILITY.md` (lines 1–64)
5. `D:\Syag-morize-evidence\docs\designs\SYAG-MASTER-PLAN-V3.md` (lines 1–72)
6. `D:\Syag-morize-evidence\docs\designs\egm-v3-codex-recheck.md` (lines 1–61)
7. `D:\Syag-morize-evidence\docs\designs\SYAG-EGM-REMEDIATION.md` (lines 1–25)
8. `D:\Syag-morize-evidence\docs\ZERO_COST.md` (lines 1–45)
9. `D:\Syag-morize-evidence\syag\__main__.py` (lines 1–1129)
10. `D:\Syag-morize-evidence\syag\__init__.py` (lines 1–30)
11. `D:\Syag-morize-evidence\syag\cli.py` (lines 1–6556)
12. `D:\Syag-morize-evidence\syag\evidence.py` (lines 1–39)
13. `D:\Syag-morize-evidence\syag\scip_ingest.py` (lines 1–363)
14. `D:\Syag-morize-evidence\syag\benchmark.py` (lines 1–121)
15. `D:\Syag-morize-evidence\syag\security.py` (lines 1–518)
16. `D:\Syag-morize-evidence\syag\ingest.py` (lines 1–405)
17. `D:\Syag-morize-evidence\syag\global_graph.py` (lines 1–218)
18. `D:\Syag-morize-evidence\syag\affected.py` (lines 1–556)
19. `D:\Syag-morize-evidence\syag\ids.py` (lines 1–254)
20. `D:\Syag-morize-evidence\syag\validate.py` (lines 1–111)
21. `D:\Syag-morize-evidence\syag\querylog.py` (lines 1–80)
22. `D:\Syag-morize-evidence\syag\symbol_resolution.py` (lines 1–1058)
23. `D:\Syag-morize-evidence\syag\extractors\base.py` (lines 1–221)
24. `D:\Syag-morize-evidence\syag\extractors\models.py` (lines 1–149)
25. `D:\Syag-morize-evidence\pyproject.toml` (lines 1–222)
26. `D:\Syag-morize-evidence\LICENSE` (lines 1–202)
27. `D:\Syag-morize-evidence\LICENSE-MIT` (lines 1–21)
28. `D:\Syag-morize-evidence\NOTICE` (lines 1–16)
29. `D:\Syag-morize-evidence\README.md` (lines 1–54)
30. `D:\Syag-morize-evidence\docs\designs\SOURCE-CANDIDATES.md` (lines 1–27)
31. `D:\Syag-morize-evidence\docs\designs\SOURCE-REVISION-SCREEN.md` (lines 1–29)
32. `D:\Syag-morize-evidence\docs\designs\COMMERCIAL-BOUNDARY.md` (lines 1–20)
33. `D:\Syag-morize-evidence\docs\designs\egm-v2-codex\consolidated_review_report.md` (lines 1–73)
34. `D:\Syag-morize-evidence\docs\qualification\final-qualification.md` (lines 1–38)
35. `D:\Syag-morize-evidence\docs\qualification\local-parity.md` (lines 1–32)
36. `D:\Syag-morize-evidence\docs\qualification\semantic-qwen3.md` (lines 1–22)
37. `D:\Syag-morize-evidence\docs\qualification\pypi-publication.md` (lines 1–50)
38. `D:\Syag-morize-evidence\docs\qualification\agent-host-contracts.md` (lines 1–46)
39. `D:\Syag-morize-evidence\docs\qualification\product-completion.md` (lines 1–36)
40. `D:\Syag-morize-evidence\scripts\verify_local_parity.py` (lines 1–146)
41. `D:\Syag-morize-evidence\scripts\verify_agent_host_contract.py` (lines 1–244)
42. `D:\Syag-morize-evidence\scripts\verify_provider_parity.py` (lines 1–264)
43. `D:\Syag-morize-evidence\tests\conftest.py` (lines 1–128)
44. `D:\Syag-morize-evidence\tests\test_explain_cli.py` (lines 1–447)
45. `D:\Syag-morize-evidence\tests\test_edge_evidence_display.py` (lines 1–25)
46. `D:\Syag-morize-evidence\tests\test_benchmark_real_query.py` (lines 1–74)
47. `D:\Syag-morize-evidence\tests\test_update_manifest_preservation.py` (lines 1–52)
48. `D:\Syag-morize-evidence\tests\test_wheel_packaging.py` (lines 1–99)
49. `D:\Syag-morize-evidence\.git` (line 1)

#### Read Partially / Targeted Sections (22 Files)
50. `D:\Syag-morize-evidence\syag\serve.py` (lines 1–4000 of 4434)
51. `D:\Syag-morize-evidence\syag\build.py` (lines 1–2700, 3550–3717 of 3717)
52. `D:\Syag-morize-evidence\syag\export.py` (lines 1–800 of 1763)
53. `D:\Syag-morize-evidence\syag\detect.py` (lines 1–800, 2800–3554 of 3554)
54. `D:\Syag-morize-evidence\syag\cluster.py` (lines 1–250 of 908)
55. `D:\Syag-morize-evidence\syag\paths.py` (lines 1–800 of 844)
56. `D:\Syag-morize-evidence\syag\cache.py` (lines 1–222 of 2725)
57. `D:\Syag-morize-evidence\syag\reflect.py` (lines 1–800 of 891)
58. `D:\Syag-morize-evidence\syag\extract.py` (lines 1–3000, 13200–15374 of 15374)
59. `D:\Syag-morize-evidence\syag\extractors\engine.py` (lines 1–2400, 5700–7900, 8300–15299 of 15311)
60. `D:\Syag-morize-evidence\syag\extractors\resolution.py` (lines 1–4600 of 5988)
61. `D:\Syag-morize-evidence\syag\watch.py` (lines 1–800, 2801–4400 of 4613)
62. `D:\Syag-morize-evidence\tests\test_scip_ingest.py` (lines 1–100 of 1670)
63. `D:\Syag-morize-evidence\tests\test_symbol_resolution.py` (lines 1–100 of 1337)
64. `D:\Syag-morize-evidence\tests\test_serve.py` (lines 1–100 of 2531)
65. `D:\Syag-morize-evidence\tests\test_benchmark.py` (lines 1–100 of 198)
66. `D:\Syag-morize-evidence\tests\test_paths.py` (lines 1–100 of 146)
67. `D:\Syag-morize-evidence\tests\test_security.py` (lines 1–100 of 598)
68. `D:\Syag-morize-evidence\tests\test_update_incremental.py` (lines 1–100 of 404)
69. `D:\Syag-morize-evidence\tests\test_update_lock_contention.py` (lines 1–100 of 220)
70. `D:\Syag-morize-evidence\tests\test_global_graph.py` (lines 1–100 of 404)
71. `D:\Syag-morize-evidence\tests\test_reflect.py` (lines 1–100 of 1042)
