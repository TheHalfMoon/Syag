# EGM Stage 8 Re-Audit Report (Cycle 2.1): Intermediate Zoom Out Review

**Target Document**: `D:\Syag-morize-evidence\docs\designs\SYAG-MASTER-PLAN-FINAL.md` (`lines 1..114`) + Companion Specs
**Audited Revision**: Frozen commit `4ed88e53b41953a673f5ae37aee3d151d5f234cf` (`feat/morize-graph-evidence`)
**Model**: `pro` (`egm-zoom-out`, conversation `2451acaa-2ac2-4c16-a165-d24cf4a4eaed`)
**Prior Reports Audited**: Stage 5 `zoom_out_report.md`, Cycle 2.1 `stage6_reaudit_report.md` (`0B/6M/5N`), `stage7_reaudit_report.md` (`1B/0M/2N`, `0B/0M/4N`, `0B/3M/4N`)

---

## Stage 8 Re-Audit Verdict: `NO-GO` (`CONDITIONAL HOLD` — `1 Blocker`, `4 Major`, `2 Nit`)

Cycle 2.1 resolved **2 of 3** Cycle 2 Stage 8 architectural blockers (`M2b` decoupling + unified `M2a` ranking, and `M0H` Tier-0 hardening extraction) and resolved nearly all of Blocker 1 (`NONE` terminal branch, `M2c` clarity, `E01`/`S01`/`R01`/`L01`/`C01`/`§3.1`/`Protocol:36`/namespace isolation). One residual normative execution blocker (`B01` Subcase 1 header split) and four Major specification defects remain on frozen commit `4ed88e5`.

---

## 1. Disposition of Cycle 2's 3 Stage 8 Architectural Blockers

1. **Cycle 2 Blocker 1 (`M0` Gates & `NONE`/`M2c` Decision Logic) — `PARTIALLY RESOLVED` (`1 Residual Blocker`)**: `NONE`, `M2c`, permanent `joern` rejection, `E01`, `S01`, `L01` (`fid`, cold CLI probes, right-censored `timeouts > 0` failing `Class P`), `pack_p95_ms = null`, `Class G` `grounding_validity_precision`, `Security & Privacy §3.1`, `Protocol:36` pipe escape, `paths.py:771`, `build.py:1030-1041`, `loc=[^\s\]]*`, `/var/tmp/syag-m0` bind mount, and `C01` wheelhouse order all resolved; `B01` Subcase 1 (`Protocol:73`) remains blocked on `_render_query`'s external header.
2. **Cycle 2 Blocker 2 (`M2b` Decoupled + Unified Ranking + `ADR-001`/`003`) — `ARCHITECTURALLY RESOLVED` (`2 Residual Majors`)**: `Class G` unlocks `M2b` directly in `mode="bfs"`; `M2a` profiles `serve.py` first and unifies CLI + MCP on `index.sqlite` if needed; canonical occurrences never spill into `index.sqlite`. Residual Majors: `M2a -> M2b` `Class P` `grounding_validity_precision >= 0.98` gate deadlock, and `manifest.json` MD5 vs SHA-256 fallback mismatch.
3. **Cycle 2 Blocker 3 (`M0H` Tier-0 Hardening Extraction) — `RESOLVED`**: All 6 Tier-0 security & offline-hygiene fixes extracted cleanly into independent post-`M0` track `M0H`; `M3`, `M4a`, `M4b`, `M5` gated on deficit/friction RFCs; `M6` (`Candidate C` pruned) & `M7` deferred.

---

## 2. Severity-Ranked Findings

1. **[Blocker] Normative `B01` Subcase 1 Fails Against `_render_query` Header (`SYAG-BENCHMARK-PROTOCOL.md:72-73`, `serve.py:1629,1874-1905,2118-2147`, `cli.py:2394`)**: Split `_render_query` header on first `"\n\n"` before asserting rendered body length `<= 600` (and specify exact `--budget 200` vs `--budget 2000` comparison).
2. **[Major] `M2a -> M2b` Transition Contradiction & `Class P` `grounding_validity_precision` Deadlock (`Master Plan:40,55-57,111-112`, `Protocol:137-139`, `Roadmap:20-21`)**: Align `Class P`'s `M2a` exit gate to `grounding_validity_precision` non-inferiority (`lower_ci >= -0.005`, matching `Class R`) and state post-`M2a` re-evaluation of `Class G` -> `M2b`.
3. **[Major] `manifest.json` MD5 vs. SHA-256 Fallback Contract Mismatch (`Architecture:113,171`, `Technical Decisions:57`, `detect.py:2651-2700,3222-3227`)**: Pre-`M1a` `manifest.json` stores 32-hex MD5 (`_md5_file`), not SHA-256; compare MD5 against `ast_hash` before computing SHA-256 when `file_hashes` is absent.
4. **[Major] `M0B` Baseline Target (`main` vs. `PR #12`), Namespace Path Reference & `install.py` Mismatches**: State unambiguously that `M0BaselineV1` scores `branch` (`2c38fc3`) alongside `E01` `main_vs_branch_parity`, define `doc_freeze_sha`, use `/var/tmp/syag-m0/runner.py` in `Master Plan:103`, and calibrate `install.py` count to **`25`** targets (`vscode` standalone + `--project` acceptance in `_project_install`).
5. **[Major] Residual `FeatureRange` Altitude Leaks, Standalone Gaps & Tense Calibration (`Master Plan:18,21,39,41,53,58-59,66,74,76,78-80,86-88,104,110,114`)**.
6. **[Nit] `L01` 5x Duplicate Output Copies (`Protocol:80`) & `pyproject.toml:13,75` `mcp`/`python` Range (`Source Acquisition:67`)**.
7. **[Nit] Minor Master Plan Completeness (`k = 20` negative scopes, `actionable_file_count`, link `COMMERCIAL-BOUNDARY.md`/`ZERO_COST.md`, blank line before `L114`)**.

**False Compromise Check**: **No false compromise detected** across `M0` read-only bounds, `Tier S` `FN` accounting, non-`fsync` disclosure, `$0.00` infra boundary, or `M0H` extraction.
