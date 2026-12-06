# Syag M0 - Baseline and source intake execution specification
Status: proposed, independent readiness re-review required. Only proposed executable phase in [V3](SYAG-MASTER-PLAN-V3.md). No runtime code, donor import or release change.

## 1. Frozen input and file boundary
main 47d5d2aaaaeb7b3499f943b43ff82188ddcca7fe; evidence branch 2c38fc3dd11c923f533ac64f477b8fad5d645f5d; permitted Graphify candidate da1245e367935c31d41d6ec99d9d9b6f6f213134 subject to exact license verification. Missing exact artifact is BLOCKED, never silently use HEAD.
| Action | Repository-relative path |
|---|---|
| Read only | syag/cli.py, syag/serve.py, syag/benchmark.py, syag/build.py, syag/evidence.py (branch), syag/scip_ingest.py, syag/paths.py, syag/cache.py, syag/security.py, syag/ingest.py, syag/reflect.py, syag/global_graph.py, pyproject.toml, LICENSE, LICENSE-MIT, NOTICE, README.md |
| Read only | tests/test_scip_ingest.py, tests/test_symbol_resolution.py, tests/test_serve.py, tests/test_benchmark_real_query.py, tests/test_benchmark.py, tests/test_paths.py, tests/test_security.py, tests/test_update_incremental.py, tests/test_update_lock_contention.py, tests/test_update_manifest_preservation.py, tests/test_global_graph.py, tests/test_reflect.py, tests/test_wheel_packaging.py, tests/test_explain_cli.py, tests/test_edge_evidence_display.py (branch) |
| Read only | scripts/verify_local_parity.py, scripts/verify_agent_host_contract.py, scripts/verify_provider_parity.py, docs/qualification/final-qualification.md, docs/qualification/local-parity.md, docs/qualification/semantic-qwen3.md, docs/qualification/pypi-publication.md |
| Create | docs/qualification/v3-m0-corpus.json - exact fixture/source manifests, hashes, labels, split, measurement runner source |
| Create | docs/qualification/v3-m0-baseline.json - exact engine/host, commands, raw result hashes, metrics, gates |
| Create | docs/qualification/v3-m0-source-intake.md - exact candidate paths/license/rights, adopt/defer/reject rationale |
| Create | docs/qualification/v3-m0-decision.md - one justified next gap or no change, failures, stop conditions |
| Modify / Delete | None |

All generated files, temporary runners, fixtures, wheels, caches and graph outputs are outside repo under a newly selected unique scratch root, e.g. D:/Syag-M0-<id>. Never overwrite existing directory. Subdirs main, branch, reference, corpus, wheelhouse, results, logs, tmp, and separate homes. No tracked runtime/test changes. Store exact scratch fixture generator and metric runner source/hashes in receipt so reproducible; if new tracked paths required stop and revise spec. Commit only sanitized public receipts, no credentials/private paths or private source.

## 2. Execution sequence and checkpoint
A. Verify clean source snapshots, hashes, exact pins, disk >=10 GiB on scratch volume and capacity for requested corpus. Git archive or isolated worktrees; never alter user's checkouts. Record OS/arch, CPU/RAM/storage, Python and dependency/artifact hashes, rg/indexer versions. Prepare compatible cached environments and run python -m pip check. No unknown build scripts. Public license/download intake before isolated offline execution only. No paid CI or external keys.
B. Freeze corpus labels, split and target thresholds before measurement. Same fixture bytes, budgets, platform and no model across comparisons. Missing fixture/artifact -> BLOCKED.
C. From each isolated snapshot with exact recorded Python executable, verify test paths exist, then run (fresh unique pytest temp per invocation):
```text
python -m pytest -q tests/test_scip_ingest.py tests/test_symbol_resolution.py tests/test_serve.py tests/test_benchmark_real_query.py tests/test_benchmark.py tests/test_paths.py tests/test_security.py tests/test_update_incremental.py tests/test_update_lock_contention.py tests/test_update_manifest_preservation.py tests/test_global_graph.py tests/test_reflect.py tests/test_wheel_packaging.py --basetemp <fresh-tmp>
python -m pytest -q -m "not serial" --basetemp <fresh-tmp-nonserial>
python -m pytest -q -m serial --basetemp <fresh-tmp-serial>
```
Branch only: python -m pytest -q tests/test_explain_cli.py tests/test_edge_evidence_display.py --basetemp <fresh-tmp-evidence>. Record pass/fail/skip/xfail, compare existing historical receipts only as context. Fixed xdist workers optional within memory, same documented settings. No automatic skip treated as pass. Focused/new deterministic regression blocks; no code fixes in M0. Network/service simulation tests record actual policy and separate qualification.
D. In each isolated environment:
```text
python -m syag extract <fixture-root> --code-only --max-workers 1 --out <fresh-output>
python -m syag query "<question>" --graph <fresh-output>/graph.json --budget 2000 --depth 2
python -m syag explain "<label>" --graph <fresh-output>/graph.json
python -m syag path "<source>" "<target>" --graph <fresh-output>/graph.json
python -m syag affected "<label>" --graph <fresh-output>/graph.json --depth 2
```
For update use separate default-output clone, extract . --code-only --max-workers 1 then update . from fixture root. Branch explain --evidence with explicit graph path. Graphify syntax from its pinned source/help, not presumed equivalent. Record stdout/stderr/exit, graph hash and actual evidence. Measure actual serve.py _read_graph/_query_graph_text through recorded temporary runner. rg --json --fixed-strings -- <identifier> <root> lexical baseline; map matches to normalized relative spans, not exact reference oracle.
E. Offline execution in isolated sandbox with independently verified outbound deny and loopback only for declared host tests. Unset provider credential vars in child env only; no account inspection or system-wide firewall changes. Record deny policy and safe connectivity control. If cannot verify denial mark BLOCKED. No paid services or hidden network.
F. Create four receipts, git diff --check, verify no existing tracked files changed. Stop if failed; retain prior usable revision and logs. No merge/tag/release. Independent evidence audit before proposing exactly one M1/M2 pilot.

## 3. Fixtures and assertions
Create deterministic UTF-8 LF fixture files, expected source byte ranges (zero-based, end-exclusive), relevant answer IDs and negative labels before extraction. Exact fixture bytes and ground truth in manifest; no model-generated truth.
- P01 Python: src/auth.py authenticate(user); src/api.py imports as login_check and calls from handle_login; other.py same name unused. Correct imported definition/reference and call separately, unrelated symbol not target.
- P02 Python shadowing: inner same-name definition and local call, explicit alias elsewhere. Correct binding or abstention; no false exact link.
- T01 TS: service.ts exports authorize, barrel.ts reexports as check, handler.ts imports check and calls; other.ts unrelated authorize. Correct reexport/ref; calls separate.
- T02 TS overload signatures and implementation, typed callers plus non-call access. Do not turn generic reference into call. Unsupported overload distinction marked unknown.
- U01 Arabic/emoji comment before symbol, Python non-ASCII identifier; assert exact UTF-8 span. Unknown range recorded missing.
- R01 edit P01, rename api.py, delete other.py, update. Old paths absent or explicitly stale; missing stale handling recorded gap. Unchanged repeat same graph modulo documented nondeterminism. Existing update lock/manifest/atomic tests and disposable interrupted update: preserve valid output or record failure.
- S01 two isolated roots with same relative names but distinct content. No cross-root leakage; security/path/global graph tests; symlink/reparse only if available. Inert hostile source comment must not cause execution/network.
- E01 branch --evidence: unverified provenance/class/path/location and escaping/cap, default explain unchanged; no truth certification.
- B01 budgets 200 and 2000; actual query output, documented truncation, bytes/estimated tokens separately. Exact cap only if tokenizer available.
- L01 deterministic numbered code files 100/1k/10k/100k, fixed fanout, 10 queries/tier. Record fixture generation and seed. Timeouts or resource limits explicitly unqualified; never extrapolate missing 100k.
- C01 build exact wheel with prepared local build tool/cache, hash it, fresh venv install --no-index --find-links <wheelhouse>, python -m syag --help and fixture query. Existing test_wheel_packaging.py; missing dependencies BLOCKED. No paid build.

Synthetic boundary cases do not prove general superiority. Representative holdout requires >=3 lawfully usable public pinned repos including Syag plus TS and Python repo selected and licensed during source intake, >=30 manually labeled held-out questions, >=100 labeled exact reference occurrences per supported language. Freeze corpus and labels before evaluation. Missing minimum -> small-scope receipt only, representative decision BLOCKED.

## 4. Measurement and selection
P01/T01 tuning, P02/T02/U01 holdout; representative split by repo/module, no duplicate content. TP/FP/FN exact identity+span, missing/ambiguous relevant prediction counts FN, unsupported visible. precision=TP/(TP+FP), recall=TP/(TP+FN), undefined denominators reported; counts, macro/micro and Wilson 95% intervals. Calls separate. Recall@10 relevant unique IDs in top ten/total relevant; citation precision current matching cited spans/all citations; report empty/missing separately. MRR mean reciprocal first relevant rank; binary nDCG@10. Unmappable graph output recorded missing, not guessed positive. Use actual current ranking, no labels in retrieval.
5 cold process launches, 30 warm queries per tier/engine, seeded order, same host and budget. Monotonic timing: cold includes graph load, warm after load; separate full extraction and one-file update. p50/p95 nearest rank, raw samples, process peak RSS method, graph/index bytes, corpus file/byte count. Timeouts failures, completed latencies separate. Targets V3 proposed not measured.
Decision: supported representative references <98% precision or <95% recall with actionable errors -> smallest M1 pilot (TS first, Python license gate); if reference satisfactory but retrieval quality/latency gap -> M2 existing lexical improvement first, FTS only demonstrated need. If both, correctness first. Candidate M2 needs +10pp Recall@10, no citation precision decrease, same baseline tests and resource targets. No representative evidence/no demonstrated gap -> no architecture change. Zero observed scope leaks, path escape or unauthorized egress required for claimed tests; no universal safety claim.
M0 PASS means complete reproducible evidence, required baseline regression receipts, verified offline denial, representative corpus and one decision (or no justified change); future product targets may fail and constitute measured gaps, not false evidence success. Distinguish FAIL vs BLOCKED. Unavailable platform only blocks its claim; core release requires qualified platforms per V3.

## 5. Source intake and exit
For each public candidate exact revision, per-file license and NOTICE, dependencies/model/data terms, minimal candidate paths and hashes, provenance, security, local compatibility and fixture. Dated ledger is not permission. SCIP schema/TS require precise toolchain and encoding review; Python NOASSERTION defer copy. GitNexus excluded, no wholesale imports; no paid dependency, no removal of required notices. No source code imported in M0.
Receipt fields: engine SHA, artifact, machine/versions, dependency/corpus hashes, commands and exits, skip/error reasons, raw result hashes, metrics, cost ownership, gate result, decision, reviewer refs. All mandatory receipts required. Fresh independent readiness review before execution, independent evidence audit after. No release or implementation approval inferred.
