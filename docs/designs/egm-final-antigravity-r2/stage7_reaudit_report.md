# EGM Stage 7 Re-Audit Report (Cycle 2.1): Critic, Structural & Style

**Target Document**: `D:\Syag-morize-evidence\docs\designs\SYAG-MASTER-PLAN-FINAL.md` (`FeatureRange`: `1..91`) + Companion Specs
**Audited Revision**: Frozen commit `4ed88e53b41953a673f5ae37aee3d151d5f234cf` (`feat/morize-graph-evidence`)
**Model**: `pro` (independent Goldfish contexts)
**Reviewers**:
- `egm-design` (`6864bfdb-c33d-487d-b4b0-95d879a0715a`)
- `egm-structural` (`b471abf1-8b49-4711-8500-c247c93fea12`)
- `egm-style` (`9b52929f-b226-4834-92e5-d6f5dd39e98b`)

---

## 1. Design Critic Re-Audit (`egm-design`, `6864bfdb-c33d-487d-b4b0-95d879a0715a`)

**Stage 7 Design Critic Re-Audit Verdict**: **CONDITIONAL HOLD — 1 RESIDUAL NORMATIVE PROTOCOL BLOCKER (`B01` Subcase 1) MUST BE FIXED BEFORE `M0B` EXECUTION** (`1 Blocker`, `0 Major`, `2 Nit`)

* **`feature-spec-standard.md` Compliance (`FeatureRange` `1..91`)**: **PASSES.**
* **Architectural & Protocol Disposition**: All Cycle 2 architectural blockers (`M2b` decoupled from `M2a`, `M0H` Tier-0 hardening extraction, `ADR-001/003/004` split-brain resolution, `M1a` `build.py`/`_TSX_CONFIG`/`P01.import`, `ContextPackV1` safety guards, `M6` `Candidate C` pruning, `E01`, `C01`, `S01`, `R01`, `L01`, `Class G`, `pack_p95_ms=null`, `NONE`, `§3.1`, `Protocol:36`) are **RESOLVED** on `4ed88e5`, with 1 remaining executable blocker (`B01` Subcase 1) and 2 Nits:

1. **[Blocker] `B01` Subcase 1 Header Length (`SYAG-BENCHMARK-PROTOCOL.md:72-74`, `serve.py:2118-2147`, `cli.py:2394`)**: `SYAG-BENCHMARK-PROTOCOL.md:73` asserts full `stdout <= 600` chars on `P01` with `--budget 200 --depth 2`, whereas `_render_query` (`serve.py:2118-2147`) prepends a `>= 107–132`-char `Graph: ...` header outside `_subgraph_to_text`'s `600`-char `char_budget`, causing full CLI `stdout` to exceed `600` chars (`>= 631–656+` chars). Strip the `_render_query` header on first `"\n\n"` (or check `--budget 250` parity / body slice `<= 600`).
2. **[Nit] `SYAG-SECURITY-AND-PRIVACY.md:43` `test_detect.py -k "symlink"` count**: Reviewer noted 11 functions + 1 parametrized case (`pytest --collect-only` actually confirmed `11` total tests in `test_detect.py -k "symlink"` because `test_detect_follows_symlinked_file` or `853` differs — verify exact pytest collection output).
3. **[Nit] Residual implementation tokens in `1..91` (`L18, L74, L86–88`) & `/var/tmp/syag-m0` path note (`Protocol:80`)**.

---

## 2. Structural Re-Audit (`egm-structural`, `b471abf1-8b49-4711-8500-c247c93fea12`)

**Stage 7 Structural Re-Audit Verdict**: **PASS (`0 Blocker`, `0 Major`, `4 Nits`)**

* **Cycle 2 Fixes Verified**: Sequential headings across all 9 docs; `1..91` vs `92..114` altitude split; clickable companion links (`SYAG-TECHNICAL-DECISIONS.md`, `§3.1`, Layer 2 `SYAG-ARCHITECTURE-FINAL.md`); zero backticked markdown links; `zero resource regression` / `actionable_file_count >= 2` / `k = 40/200` aligned; `ADR-009` status symmetry.
* **Nits (`4`)**: Include `k = 20` negative scopes & `actionable_file_count` in `FeatureRange` `L51-L54`; link backticked `COMMERCIAL-BOUNDARY.md` (`L42`) and `ZERO_COST.md` (`L74`); convert 7 plain-backticked companion refs in companion specs into links; add blank line before `L114` bullet.

---

## 3. Style Re-Audit (`egm-style`, `9b52929f-b226-4834-92e5-d6f5dd39e98b`)

**Stage 7 Style Re-Audit Verdict**: **CONDITIONAL PASS (`M0`-Ready; `0 Blocker`, `3 Major`, `4 Nit`)**

* **Cycle 2 Fixes Verified**: `Protocol:36` pipe escape, zero backticked links, `pyproject.toml`/`serve.py`/`paths.py`/`ZERO_COST.md` calibrations, unambiguous `M1`/`Class R/G/P`/`M0B` thresholds, removed `P01–U01`/`R01–C01`/`22+`/`cleanly`/premature `"Final"`, and `1..91` altitude discipline.
* **Majors (`3`)**:
  1. `SYAG-AGENT-INTEGRATION-PLAN.md:4,12,24-26`: Calibrate `install.py` `--project` support (cursor/kiro/codebuddy/kilo accept `--project` in `_project_install()`) and `25` host targets (counting standalone `vscode`).
  2. `SYAG-ARCHITECTURE-FINAL.md:113,171` & `SYAG-TECHNICAL-DECISIONS.md:57`: `manifest.json` (`ast_hash`/`semantic_hash`) uses **MD5** (`detect.py:2651-2700`), not SHA-256 — distinguish MD5 fallback from SHA-256 `file_hashes` explicitly.
  3. `SYAG-MASTER-PLAN-FINAL.md:21,86,88`: Calibrate tense (`"projected to create ... (measured in L01)"`, `"trigram-guard bypasses"`, `"mapped for verification"`, `"would be mitigated"`).
* **Nits (`4`)**: Explicit `M2c` size ratio / align `ADR-001` with `Class P`; clarify `--budget 200` `remaining > 0` in `Roadmap:21`; calibrate phrasing at `Master Plan:20,30,86,88`; match `pyproject.toml` `mcp>=1,<3` & `>=3.11.5,<3.15` in `Source Acquisition:67`.
