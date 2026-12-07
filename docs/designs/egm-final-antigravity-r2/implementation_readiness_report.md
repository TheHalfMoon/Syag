# EGM Stage 9 Report (Cycle 2): Implementation Readiness, Codebase Details & Style

**Target Document**: `D:\Syag-morize-evidence\docs\designs\SYAG-MASTER-PLAN-FINAL.md` (`DetailedRange`: lines `67..85`) + Companion Execution Specs
**Audited Baseline**: Frozen commit `7d2b02098ea2e1914f931db5d879e20c29e26234` (`feat/morize-graph-evidence`)
**Model**: `pro` (independent Goldfish contexts)
**Reviewers**:
- `egm-implementation-readiness` (`59111179-5bec-41c4-a838-a01b4e774035`)
- `egm-codebase-details` (`b6abc8f7-ebb0-4d2e-8ada-04271e17c1cc`)
- `egm-style` (`3d2658fc-77a5-422e-84ee-45d7fa2e1e9a`)

---

## 1. Implementation Readiness (`egm-implementation-readiness`, `59111179-5bec-41c4-a838-a01b4e774035`)

### M0 READINESS VERDICT: `NO-GO` (`3 Blocker`, `3 Major`, `1 Nit`)

Single-pass `M0` execution is blocked by 3 Blockers and 3 Major gaps where prescribed `M0` commands/assertions either fail deterministically against the frozen codebase (which must remain unmodified) or leave mandatory `M0A`/`M0B` construction decisions to the implementer. Downstream `M1`–`M7` phase boundaries are cleanly partitioned overall, with one re-baseline clarification needed between `M1` and `M2a`.

1. **[Blocker] `B01` Deterministic Budget Truncation Assertions Cannot Pass on Frozen Code** (`SYAG-BENCHMARK-PROTOCOL.md:70`, `SYAG-MASTER-PLAN-FINAL.md:77`, `syag/serve.py:1629,1823-1905,2143-2147`, `syag/cli.py:2394-2398`):
   - On `P01`, `"Resolve Command make_context Context invoke"` returns `"No matching nodes found."` (`24` chars) and exits `4` identically at `--budget 200` and `--budget 2000`, failing `len(out_200) < len(out_2000)`.
   - On `pallets/click`, `_render_query` + `_subgraph_to_text` places `[!] TRUNCATED:` notice and end marker explicitly **outside** `char_budget = token_budget * 3` (`serve.py:1890-1892`), extends `cut_at` for `seed_hits`, and returns `[i] Complete answer over budget...` + full output when `cut_count == 0`, so total stdout at `--budget 200` exceeds `600` chars by design.
2. **[Blocker] `C01` Clean-Venv Offline Packaging Verification & `M0A` Wheelhouse Commands Fail** (`SYAG-BENCHMARK-PROTOCOL.md:78-79,123`, `SYAG-MASTER-PLAN-FINAL.md:74,77`, `pyproject.toml:2,14-55,147,153-173`, `tests/test_wheel_packaging.py:22-30,56-59`):
   - Clean venv installing only `syag-*.whl` lacks `pytest`, `build`, `wheel`, and `setuptools>=83.0.0` (which are in `[dependency-groups] dev`), causing `test_wheel_packaging.py:57-59` to skip or fail.
   - `M0A` runs `pip wheel --no-build-isolation .` before `setuptools>=83.0.0` + `wheel` are cached/installed, passes invalid `-e` to `pip download -d "$SCRATCH/wheelhouse" -e ".[all]"`, does not pin `pip >= 25.1` (required for `--group dev`) or provide `dev-reqs.txt` fallback, and mixes `$SCRATCH_VENV` vs separate wheel venv paths (`cd "$SCRATCH/branch"` missing).
3. **[Blocker] `M0A` Corpus Construction (`scip-python` / `scip-typescript`, `reference_cases[]`, `questions[]`, `negative_scope_ids[]`) Incomplete** (`SYAG-BENCHMARK-PROTOCOL.md:78,109-112,139`, `syag/scip_ingest.py:1-31`):
   - Missing `scip-python` / `scip-typescript` / Node.js / `protobuf` (`scip.proto`) install and execution commands in `M0A` (and frozen `scip_ingest.py` is JSON-only).
   - Ambiguous Tree-sitter identifier extraction per statement type (`call`, `call_expression`, `import_from_statement`, `import_statement`, `export_statement`) and whether external/stdlib targets are excluded *before* `random.Random(42).sample`.
   - Missing deterministic construction/oracle rules for `questions[]` (`k=40`, depth 1-hop vs `depth=2`) and missing `M0B` check for `negative_scope_ids[]` (`k=20`).
4. **[Major] `M0BaselineV1` Schema & `M0B` Procedure Omissions** (`SYAG-BENCHMARK-PROTOCOL.md:12-13,59-76,140`, `SYAG-MASTER-PLAN-FINAL.md:21,74,77-78`): Clarify `main` vs `PR #12` keying in `M0BaselineV1`, define `pack_p95_ms: null` in `M0`, state clustered vs `--no-cluster` `L01` graph choice, and write exact `extract` / `update` commands/flags for `P01`–`U01`, `S01`, `R01`, and the 4 corpus repos.
5. **[Major] `SYAG-SECURITY-AND-PRIVACY.md` §3.1 `path_traversal` (`outside_root` -> `out_of_root`) & `interrupted_output` `skipif` Contradiction** (`lines 35,44,48`, `tests/test_detect.py:865,879,3499-3509`, `tests/test_atomic_writes.py:40-58,196-205,339-353`).
6. **[Major] `R01` `semantic_hash == ""` Expectation, `Tier L` Container ID (`_is_file_node_label` vs `Path.stem`), and `NODE` Regex `loc=[^\s\]]*`** (`SYAG-BENCHMARK-PROTOCOL.md:68,79,90,94`).
7. **[Nit] Downstream Gating Clarification (`M1 -> re-measure M0B before M2a`), `paths.py:771` vs `cli.py:6061`, `S01` `EXIT_AMBIGUOUS`, `"edges"` in `cli.py:6063` vs `"links"` in `watch.py:3766`**.

---

## 2. Codebase Details Audit (`egm-codebase-details`, `b6abc8f7-ebb0-4d2e-8ada-04271e17c1cc`)

### Codebase Details Verdict: `NOT READY` (`3 Blocker`, `3 Major`, `4 Nit`)

1. 🔴 **Blocker — `B01` Contradicts `_subgraph_to_text` (`serve.py:1629,1823-1905`) & `P01` Query Absence**: Wrapper notices intentionally sit outside `char_budget`; `cut_count == 0` emits full output; `P01` returns identical 24-char `"No matching nodes found."` for both budgets.
2. 🔴 **Blocker — `C01` Invalid `pip download -e ".[all]"` (`SYAG-BENCHMARK-PROTOCOL.md:78`)**: `-e` fails on `pip download` (`no such option: -e`); must download `".[all]"` without `-e`.
3. 🔴 **Blocker — `SYAG-SECURITY-AND-PRIVACY.md:44-45` Wrong Selector & Test Count**: `-k "outside_root"` matches Office sidecar fallback (`test_detect.py:3499-3509`), whereas traversal skipping is `-k "out_of_root"` (`865,879`); `-k "symlink"` in `test_detect.py` collects **11** tests (not `10`, including parametrized `[in-root-symlink]` at `L3650`).
4. 🟡 **Major — `Tier L` `NODE` Regex Fails Empty `loc=` (`SYAG-BENCHMARK-PROTOCOL.md:94`, `serve.py:1754`)**: Sourceless stubs emit `loc= community=...`; use `(?P<loc>[^\s\]]*)` and filter empty/None stubs cleanly at `L97`.
5. 🟡 **Major — `SYAG-AGENT-INTEGRATION-PLAN.md:13-19` Install/Uninstall & OpenCode Behavior**: Non-project defaults (`antigravity`/`amp`/`agents`/`devin`/`pi`/`vscode`), unsupported `--project` flags on 5 hosts, `--remove` exit `1` only on `syag uninstall` (per-host `uninstall --remove` exits `0`), `antigravity` global (`~/.gemini/config/skills/syag/SKILL.md` + `.agents/{rules,workflows}/syag.md`) vs `--project` (`.agents/skills/syag/SKILL.md`), and `opencode` install plugin writes inside `syag/install.py:1135-1136,1995-2007,2137-2138` (not `__main__.py`).
6. 🟡 **Major — `SYAG-SOURCE-ACQUISITION-FINAL.md:21,59` Incorrect `tree-sitter` Floor**: States `>= 0.23.0`, whereas `pyproject.toml:22-30` pins `"tree-sitter>=0.25,<0.26"` explicitly for ABI 15 grammars.
7–10. 🔵 **Nits**: `paths.py:771-797` vs `cli.py:6061` (`Protocol:75`); `ZERO_COST.md:19` (blank) -> `:31-33` (`Zero-Cost:58`); `detect.py:2504-2510` file-level `_resolves_under_root` vs missing directory `os.walk` reparse pruning/tests (`Security:16`); PEP 735 `--group dev` requires `pip >= 25.1`.
*(Verified accurate: all 10 half-open UTF-8 byte spans, `ev/explain`, `env vars`, `limits`, `build.py`/`extract.py`/`serve.py`/`security.py` line citations, and remaining pytest counts.)*

---

## 3. Stage 9 Style Review (`egm-style`, `3d2658fc-77a5-422e-84ee-45d7fa2e1e9a`)

### Stage 9 Style Verdict: `NO-GO` (`4 Blocker`, `6 Major`, `3 Nit`)

1. **ST-1 [Blocker]**: `Master Plan:74,77` sample-count `>= 40/200/20` contradicts exact `k = 40/200/20` (`Protocol:110-112`, `Roadmap:69`), and `L77` truncates `pip install --no-index --find-links ...` while conflating `-e ".[all]"` with `C01`.
2. **ST-2 [Blocker]**: `Protocol:70` (`B01` query vs `P01`) + `Protocol:78-79` (`C01` running `pip wheel .` inside `$SCRATCH/wheelhouse` instead of repo root + missing `pytest`/`build` inside clean wheel venv).
3. **ST-3 [Blocker]**: Bare `§3.1` (`Master Plan:77`, `Roadmap:73`) misdirects readers from `SYAG-SECURITY-AND-PRIVACY.md` to `SYAG-BENCHMARK-PROTOCOL.md §3.1`, and `Security:47` omits `SYAG-BENCHMARK-PROTOCOL.md` before `R01 synthetic check (§2.3)`.
4. **ST-4 [Blocker]**: `Master Plan:85` claims `M5` achieves `Full Cross-OS PASS Qualification`, contradicting `Security:46,49` (`windows_reparse_point` always `NOT RUN/UNQUALIFIED` on POSIX).
5. **ST-5 [Major]**: Backwards/overlapping ranges `R01–C01`, `P01–U01`, and `Roadmap:33` (`M1a–M3` omitting `M1b`).
6. **ST-6 [Major]**: `Master Plan:82-85` missing `NONE` branch, omitted per-language / `actionable_file_count >= 2` detail, conflicting `M2a -> M2b -> M2c` vs single-phase `ADR-012`, `approx_char4 token alignment` misnomer, `post-M2` wording vs `M4b`/`M5` prerequisites.
7. **ST-7 [Major]**: `Protocol:75,76,94,96,132,140` (`cli.py:6061`, undefined `path_same_symbol_span`, undefined `pack_p95_ms` in `M0`, regex prose vs `.*?`).
8. **ST-8 [Major]**: Write-boundary drift across `Master Plan:71` / `Protocol:14` / `Roadmap:12,16,76`, path drift (`$HOME/syag-m0-<id>` vs `-run`, `$SCRATCH/graphify` vs `repos/graphify`), SHA drift, `M0A` vs `M0B` deliverables under Step 2.
9. **ST-9 [Major]**: Descriptive vs imperative verbs (`Master Plan:71-85`), `syag/` prefix omitted on `build.py`, incomplete CLI fragments with `...` (`Roadmap:71-72`).
10. **ST-10 [Major]**: Defensive meta-commentary & jargon (`Roadmap:33,73`, `Security:39`, `Master Plan:85`, `Decisions:77`).
11–13. **ST-11..13 [Nits]**: Duplicate `uninstall`, plain-text `§` citations, redundant parens (`L82`), `M4` vs `M4a`, `LadybugDB/ladybug` name, `RRF` wording in `Decisions:52`.
