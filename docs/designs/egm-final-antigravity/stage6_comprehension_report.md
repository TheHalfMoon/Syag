# Stage 6 — Comprehension Verification Report (Cycle 1)

**Target Document**: `docs/designs/SYAG-MASTER-PLAN-FINAL.md` (`FeatureRange` 10–55, `DetailedRange` 56–88)
**Frozen Commit**: `7b55a9db480ef061d070193f9188057aafe014d4`
**Reviewer (`Model="pro"`, No `GoldfishContext`, No Companion Docs, No Standard)**: `egm-comprehension` (`959dac1c-fed6-466e-adf3-9225af6709ed`)
**Totals**: `3 Blocker`, `7 Major`, `2 Nit`

---

## Verbatim Report — `egm-comprehension` (`959dac1c-fed6-466e-adf3-9225af6709ed`)

Stage 6 Comprehension Verification (`Mode: REVIEW`) complete.

**Read Scope**:
- Read ONLY `D:\Syag-morize-evidence\docs\designs\SYAG-MASTER-PLAN-FINAL.md`, lines **1–88** (entire file: Header lines 1–9 for self-containment verification, `## Feature Design` lines 10–55, and `## Detailed Implementation Plan` lines 56–88). Zero external companion files or standards were read.

---

### What this proposes
This document specifies the master plan for Syag 2.0, a local-first, offline-capable code and context intelligence engine exposed via a CLI and MCP server for developers and AI coding agents. For immediate execution, it authorizes only Milestone `M0`—a read-only qualification baseline run in disposable `/tmp` scratch (including an isolated Linux network namespace) across four pinned Python/TypeScript repositories and a synthetic test suite—producing four qualification receipts under `docs/qualification/` without modifying existing source files. Subsequent milestones (`M1a` through `M7`) are gated behind `M0B` outcomes and phase-readiness gates, proposing AST UTF-8 byte spans and SCIP protobuf indexing (`M1`), derived SQLite FTS5/BM25+RRF search and `ContextPackV1` compilation (`M2`), clean-room SQLite local project memory (`M3`), multi-repo isolation and optional document ingestion (`M4`), a 7-host agent installer (`M5`), Polar.sh Merchant-of-Record licensing for a Pro add-on alongside the free Apache-2.0 core (`M6`), and optional offline CPU vector search plus Windows/macOS capability sign-off (`M7`).

### How the existing system works, per this document
Per this document, the existing Syag codebase (`TheHalfMoon/Syag`, across `main` and PR `#12` branch `feat/morize-graph-evidence`, with `Graphify` noted as a historical baseline) is a local Python CLI and MCP tool that stores a NetworkX code graph atomically in `syag-out/graph.json` (under a `"links"` key) alongside `syag-out/manifest.json` and `.syag_learning.json`, and exposes commands including `extract --code-only`, `update`, `query`, `explain`, `path`, `affected`, and `serve`. Today, `syag/build.py` emits 1-based line locations (`"L<n>"`) rather than UTF-8 byte spans and strips `local_alias`, while querying and text rendering involve `_query_graph_text`, `_subgraph_to_text`, `_search_tokens` (whose `"_"` guard disables `_trigram_candidates`), and `_get_trigram_index(G)`. Existing document ingestion defaults to `syag/ingest.py`, multi-repo coordination references `global_graph.py`, and existing safety controls include `syag/paths.py` path-traversal/symlink/junction checks and `redact_secrets`. However, the document contains no architectural overview of the current system, does not explain what `feat/morize-graph-evidence` (`PR #12`) changed relative to `main`, and blurs current safeguards with future milestone invariants.

---

### Findings

1. **Severity**: Blocker
   **Affected Scope**: Milestone gating & sequencing logic (`## Detailed Implementation Plan`, lines 60, 71, 78, 82)
   **Discrepancy Description & Rationale**: There is an unresolved logical contradiction between conditional phase selection and strict sequential execution. Line 60 states that `M1a–M7` remain "gated behind `M0B` empirical selection"; line 71 expects `docs/qualification/v3-m0-decision.md` to record `Selected Next Phase`; and line 78 states statistical decisions use `M1 > M2 precedence`. Yet line 82 states that following `M0B`, "engineering proceeds strictly sequentially" through `M1a`, `M1b`, `M2a–M2c`, `M3`, `M4a–M4b`, and `M5–M7`. A fresh reader cannot determine whether `M0B` can skip `M1` and start at `M2` (or vice versa), what `M1 > M2 precedence` decides, or what happens if `M0B` finds zero qualifying deficits.

2. **Severity**: Blocker
   **Affected Scope**: Acceptance targets & statistical decision gates (`## Feature Design` §1, lines 28–30; §2, line 41; `## Detailed Implementation Plan` §4.2, lines 75, 78)
   **Discrepancy Description & Rationale**: Critical evaluation classes and metric definitions are undefined throughout the document:
   - **`Class R`, `Class G`, and `Class P`** (lines 29, 41, 78): Referred to both as "deficit class" and "release classes," these three classes are never defined anywhere in the document (nor linked to a definition on line 29). Furthermore, line 29 specifies a recall formula only for `Class R` (`>= min(0.10, 0.50 * (1 - baseline))`) while leaving `Class G` ("citation fix") and `Class P` ("resource fix") with no quantitative pass/fail criteria, and leaves `baseline` (whether `main`, `Graphify`, or `M0B`) and the target metric of "lower 95% cluster-bootstrap confidence bound > 0" unstated.
   - **`ABSTENTION`** (line 78): Never explained when Syag abstains, how abstention is detected, or which evaluation metric (`tier_s_metrics`, `tier_l_metrics`, or `retrieval_metrics`) counts it in the `FN` denominator.
   - **`supported` precision** (line 28) & **`budget=2000` units** (lines 30, 75): "Held-out supported precision" never defines what "supported" means, and `budget=2000` never specifies its unit (tokens, characters, bytes, or graph nodes).

3. **Severity**: Blocker
   **Affected Scope**: Historical defects `d607f7f` and synthetic suite IDs (`## Feature Design` §1 line 30, §2 line 46; `## Detailed Implementation Plan` §4.2 lines 73–78; §5 line 83)
   **Discrepancy Description & Rationale**:
   - Line 46 introduces the synthetic suite as `P01–L01` (written as a range, though actual IDs include `C01`, `E01`, `L01`, `P01`, `P02`, `R01`, `S01`, `T02`, `T02.noncall`, `U01`, `U01.use`). None of these synthetic tests—what each tests, its input corpus, or its expected output—are defined anywhere in the document. For example, line 75 justifies `Tier L` mapping because it avoids "colliding on `P02` line 5," which is incomprehensible without knowing what `P02` line 5 contains.
   - Section 4.2 (lines 73–78) is framed entirely around "All 6 cross-reviewer Blockers and all Major/Nit execution bugs found against `d607f7f`." `d607f7f` is never introduced (it is not one of the commits listed in line 4), and the 6 Blockers are never enumerated, forcing a naive reader to guess what prior errors are being patched.

4. **Severity**: Major
   **Affected Scope**: Missing existing-system baseline, `Graphify` relationship, and `main` vs. `PR #12` (`feat/morize-graph-evidence`) diff (Lines 4, 16, 25, 31, 39, 42–44, 52, 64–65, 69, 75–77)
   **Discrepancy Description & Rationale**: The document assumes the reader already knows how Syag currently works. Scattered implementation details (`syag/build.py:2336`, `cli.py:2935`, `EXIT_AMBIGUOUS = 3`, `syag/ingest.py`, `syag/paths.py`, `global_graph.py`, `_query_graph_text`, `_subgraph_to_text`, `_search_tokens` `"_"` guard disabling `_trigram_candidates`, `_get_trigram_index(G)`, `redact_secrets`, `syag-out/manifest.json`, `.syag_learning.json`, `local_alias`, `--no-cluster`, and the 7 core commands on line 31) are referenced without ever explaining what each component or command currently does. Moreover, `M0B` evaluates both `main` (`47d5d2a...`) and the "Evidence-display branch" (`feat/morize-graph-evidence`, `PR #12`, `2c38fc3...`), yet the document never states what `PR #12` changed relative to `main`, nor how Syag historically relates to `Graphify` (line 16).

5. **Severity**: Major
   **Affected Scope**: Milestone definitions, sub-milestone boundaries, and forward references (`## Feature Design` lines 25, 28–31, 39–41, 51; `## Detailed Implementation Plan` lines 58–60, 80–88)
   **Discrepancy Description & Rationale**:
   - Milestone codes (`M0`, `M0B`, `M1`, `M1a`, `M1b`, `M2`, `M2a`, `M2b`, `M7`) are used heavily throughout `## Feature Design` (lines 25–51) before `M0` is introduced at line 58 or `M1a–M7` are summarized at lines 82–88.
   - `M0A` vs. `M0B` (line 60) is never unpacked into concrete steps or a handoff gate.
   - `M2a–M2c` (line 85) and `M4a–M4b` (line 87) are collapsed into single bullets even though lines 39 and 41 treat `M2a` and `M2b` as distinct gating boundaries—leaving unclear what separates `M2a` from `M2b` or what "storage escalation" in `M2c` entails.
   - Line 88 groups `[vectors]` (`sqlite-vec` + `fastembed`) and "Windows/macOS capability sign-off" together into `M7`. Because line 41 gates `[vectors]` strictly on FTS5+RRF failing the `Class R` recall gate after `M2b`, it is unclear whether Windows/macOS capability sign-off is also conditionally skipped if FTS5+RRF passes, and why cross-OS capability sign-off is deferred to the final milestone.
   - "Phase readiness gates" (lines 60, 82) are never defined inline.

6. **Severity**: Major
   **Affected Scope**: `ContextPackV1` (`M2`) and `Project Memory` (`M3`) models and entrypoints (`## Feature Design` lines 31, 42–43, 52; `## Detailed Implementation Plan` lines 85–86)
   **Discrepancy Description & Rationale**:
   - Line 42 and line 85 introduce `ContextPackV1`, "greedy span-deduplicated packing," `approx_char4`, and `compile_context`, without defining what fields `ContextPackV1` contains, what units are being packed, or whether `compile_context` is an MCP tool, Python API, or CLI subcommand (it is absent from the core CLI command list on line 31).
   - Line 43 and line 86 introduce `Project Memory` (`memory.sqlite`, `Scope`, `Assertion`, `EvidenceRef`, `Relation`, `MutationLog`, `approve`, `CONTRADICTS`, `SUPERSEDES`, `NEEDS_REVALIDATION`, `forget/restore`, `.syag_learning.json`, and "normative memory" on line 52) purely as schema and state names. The document never explains what assertions represent, how they are generated or proposed by agents/users, or how `.syag_learning.json` relates to `memory.sqlite`.

7. **Severity**: Major
   **Affected Scope**: Commercial licensing, Pro add-on boundary, and offline lease mechanics (`## Feature Design` lines 24, 45; `## Detailed Implementation Plan` line 88)
   **Discrepancy Description & Rationale**: Line 45 states the Apache-2.0 OSS core is permanently local/free and line 88 introduces a "Pro add-on distribution preserving Apache-2.0 OSS core," yet the document never defines what features or packages belong in the Pro add-on versus the OSS core. Additionally, line 45 cites Polar.sh-specific terms ("file/repo benefits," "Saudi Stripe Connect Express payouts") without explanation and does not explain how a "14-day Ed25519 offline lease" is generated and verified when Polar.sh's unauthenticated customer-portal endpoints (`activate`, `validate`, `deactivate`, line 24) are used and self-hosted license servers are rejected.

8. **Severity**: Major
   **Affected Scope**: Agent host count inconsistency and `M5` contract verification (`## Feature Design` line 23 vs. `## Detailed Implementation Plan` line 88)
   **Discrepancy Description & Rationale**: Line 23 lists exactly **6** coding agents (`Codex`, `Claude Code`, `Antigravity`, `Cursor`, `OpenCode`, `Gemini CLI`), whereas line 88 mandates completing a **7-host** idempotent installer and `verify_agent_host_contract.py` gates (`M5`). The 7th host is never named, and what `verify_agent_host_contract.py` checks is unexplained.

9. **Severity**: Major
   **Affected Scope**: Security capabilities, `M0B` environment flags, and present-vs-future tense ambiguity (`## Feature Design` §3 lines 50–52; `## Detailed Implementation Plan` line 77)
   **Discrepancy Description & Rationale**:
   - Line 50 lists 8 security capabilities (`scope`, `path_traversal`, `symlink`, `windows_reparse_point`, `stale_evidence`, `interrupted_output`, `egress_denial`, `credential_free_core`) and 3 status values (`PASS`, `NOT RUN/UNQUALIFIED`, `BLOCKED`) without defining any of the 8 capabilities or pass criteria inline (relying solely on external `SYAG-SECURITY-AND-PRIVACY.md §3.1`).
   - Line 51 classifies `SYAG_NO_AUTO_REFRESH=1`, `PYTHONHASHSEED=0`, and `SYAG_PY_FACT_WORKERS=1` under "scrubbed API-key env vars," even though those are determinism, refresh, and concurrency flags rather than API keys; `SYAG_BACKEND`, `SYAG_NO_AUTO_REFRESH`, and `SYAG_PY_FACT_WORKERS` ("facts") are never explained. The purpose of the "positive `127.0.0.1` check" (e.g., whether loopback socket binding or Syag itself is tested against `127.0.0.1`) is also unstated.
   - Line 52 uses present tense for both existing safeguards (`syag/paths.py`, `redact_secrets`) and unbuilt milestone features (`256 MiB SCIP read limits` from `M1b`, `cannot self-promote to normative memory` from `M3`), obscuring which guarantees exist in `M0` today versus future releases.

10. **Severity**: Major
    **Affected Scope**: `M0` corpus/retrieval specifications and FTS5 retrieval details (`## Feature Design` line 41; `## Detailed Implementation Plan` lines 68–70)
    **Discrepancy Description & Rationale**:
    - Line 68 cites "exact tuning/holdout paths," "40+ questions," "200+ reference occurrences," and "20+ negative audit scopes" without explaining how questions or negative audit scopes are evaluated or why `M0` separates tuning from holdout paths.
    - Line 69 lists `retrieval_metrics` and `synthetic_results` in `M0BaselineV1` without defining what metrics `retrieval_metrics` contains.
    - Line 70 cites a "Composite/Transitive Audit" in `v3-m0-source-intake.md` without explaining whether it audits corpus repository dependencies, Syag's Python dependencies, or upstream copied files.
    - Line 41 specifies FTS5 `weights 10 / 4 / 1` without naming the three indexed columns being weighted, and mentions a `ripgrep` fallback without specifying what triggers it.

11. **Severity**: Nit
    **Affected Scope**: Missing ADRs in Section 2 table (`## Feature Design` §2, lines 35–46)
    **Discrepancy Description & Rationale**: Line 35 states "Every foundational choice is recorded cleanly in `SYAG-TECHNICAL-DECISIONS.md` (`ADR-001`–`ADR-012`)," but the table on lines 37–46 covers only `ADR-001`, `ADR-002`, `ADR-004`, `ADR-005`, `ADR-006`, `ADR-007`, `ADR-010`, and `ADR-011`, leaving `ADR-003`, `ADR-008`, `ADR-009`, and `ADR-012` unmentioned anywhere in the document.

12. **Severity**: Nit
    **Affected Scope**: Minor terminology, formatting, and precision inconsistencies (Lines 22, 25, 30–31, 39, 43, 46, 52, 65–68, 76–78, 84)
    **Discrepancy Description & Rationale**:
    - `Tier S` and `Tier L` (line 25) do not spell out what `S` and `L` abbreviate (presumably Span and Line).
    - External projects `graphiti` (lines 39, 43), `mem0` (line 43), and `PolyForm gitnexus` (line 43) are named without links or brief explanations; "clean-room" (line 43) does not specify clean-room relative to which project; `[docs]`, `[docs-heavy]`, `[vectors]` (lines 44, 87–88) are not explicitly introduced as `pyproject.toml` extras; `N_repo=1` (line 46) is unexplained shorthand for single-repo evaluation.
    - Line 22 defines RRF as `sum(1 / (60 + rank_i))`, but does not state how 1–2 hop graph neighborhood traversal yields an ordered `rank_i`.
    - Memory metrics vary slightly across lines: `VmHWM` (line 30), `RSS` (line 39), and `VmHWM RSS` (line 77).
    - Line 65 exports `Evidence-display branch (2c38fc3... + current branch HEAD)` while line 67 writes the 4 receipts onto the "Active Qualification Branch"—creating slight ambiguity over whether those are the same branch and why both `2c38fc3...` and `current branch HEAD` are listed. Also, the `v3-` prefix in `v3-m0-*` (lines 68–71) is unexplained.
    - Line 76 mixes closed bracket notation `src/overload.ts:1 ([16, 20])` with half-open UTF-8 span notation `[54, 59) -> [22, 27)`, and references `calls`/`indirect_call`/`references` edge types without summarizing the graph edge schema.
    - Line 78 writes `[250] / [9749]` without explicitly stating these are the 0-indexed 2.5th and 97.5th percentile indices of 10,000 sorted bootstrap resamples.
    - Line 84 says `M1b` prioritizes "TypeScript over Python" and enforces "traversal bounds" without clarifying whether that means implementation sequence or symbol precedence, or what bounds apply.
    - Line 52 retains `LICENSE-MIT` and `NOTICE` alongside `Apache-2.0` (line 45) without noting their provenance (presumably `Graphify`).
    - Line 31 contains a stray literal backslash escape: `\$0.00/subscriber-month`.
