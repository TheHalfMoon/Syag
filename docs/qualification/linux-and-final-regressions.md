# Linux and final Windows regressions

Status: targeted pass; final exact-revision qualification pending.

- Windows non-serial full suite at 714963190247b48742c492d20ba2fdb5131e9ac2: 12,639 passed, 2 failed, 276 skipped, 5 xfailed, no setup errors, 411 warnings.
- Ubuntu WSL focused suite at the same revision: 864 passed, 3 failed, 4 skipped. Initial environment failed before tests due to temporary files on DrvFS; rerun used native Linux temporary storage.
- Fixes: handle gh executable OSError as unavailable, preserving MCP error semantics; exclude inaccessible PATH entries in the shell test harness. 157 targeted tests passed on each of Windows and Linux.
- Windows remaining failures: stale version fixture used 0.8.36, newer than Syag 0.1.0; use 0.0.0 for older version test and add a separate newer-version downgrade guard, including destination in warning. Wiki NAME_MAX emulation scoped to budget computation, preserving real filesystem writes; Unicode article reads explicit UTF-8. First retest 80 passed and 2 failed due to mock scope, final retest 82 passed.
- Installed 0.1.0 wheel from 884e38e: isolated extraction/query/path and actual MCP stdio query passed; 24/24 project-scoped integrations installed in isolated fixtures. No actual provider inference verified.
- Multilingual fixture comparison against original source snapshot: canonical node, edge and hyperedge arrays matched (28 nodes, 30 edges, 0 hyperedges).
- Serial Windows tests started with patched source; final result not yet available. macOS device did not respond. Exact final build, serial and complete regression qualification remain open. No release or publication.

## Serial Windows qualification

Serial suite: 279 passed, 1 failed, 13 skipped. The sole failure expected native backslashes in an otherwise correct persisted portable graph source path. Corrected the assertion to require the forward-slash path on every OS. Complete language lifecycle module retest: 24 passed, 1 skipped. No runtime change. Full exact-revision rerun remains required.
