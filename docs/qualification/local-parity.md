# Local product parity — reference snapshot

This audit compares the licensed source revision recorded in SOURCE_PROVENANCE.md with the shipped Syag v0.1.0 engine (874e10ed80b75ebd20a10924c09d23486d56cec2).

## Results

- All 111 original Python modules, all 2,169 directly declared class/function symbols, all 698 original Python test files, and all 30 optional dependency groups are retained. The normalized Python AST audit found 92 identical modules and 19 changed modules; 672 identical test files and 26 changed test files. This distinguishes preservation of the public implementation from byte-for-byte identity.
- The reproducible differential audit on 145 reference fixture files passed: 64 discovered CLI commands, 69 flags, 933 nodes, 1,103 edges and the entire graph, including community assignments. No source symbol names or community assignments were normalized. Only absolute fixture paths, collection ordering and added Syag version metadata were normalized.
- The first comparison used different fixture directory basenames. Go package IDs use the directory basename by design, and this altered the weighted graph topology. With identical basenames the discrepancy disappears. The clustering implementation was not modified or weakened to produce the result. A separate identical-input clustering comparison across five runs per implementation (25 pairwise comparisons) also matched all 100 communities.
- On the same fixtures, query, path, explain, affected, god-nodes, cycles, multigraph diagnostics and benchmark produced equal outputs after normalizing product command/path identifiers only; all exited 0.
- Independent wheel installs on Windows Python 3.11.15, 3.13.14 and 3.14.0 passed extraction, clustering and call-path assertions, with three nodes and three edges in each fixture. Python 3.12 was qualified previously. The outer PowerShell log wrapper exited 1 after native diagnostic output on stderr; all three individual test markers reported PASS.
- The 31 localized guides now include restored technical sections, rather than only quickstarts. A detailed English reference, the current tested user guide and local link checks accompany them. Native-language review and new English-only details remain separate editorial work.

## Reproduce

Use the exact licensed source checkout, its tracked fixtures and a shared dependency environment. Run:

    python scripts/verify_local_parity.py --reference-root /path/to/reference --reference-module <reference_package> --output /path/to/new/receipt

The script uses fresh isolated fixture directories with the same basename and explicit no-model backends. See local-parity-receipt.json for the exact receipt.

## Scope and limitations

This is strong differential evidence for the local deterministic product, not a proof of all possible inputs or third-party service behavior. The hosted service and pricing website are deferred and their implementation is not in the licensed source snapshot. Paid inference services are not exercised. The published preview's prior qualification, including its original timeout and unchanged successful rerun, is documented in the release notes. Provider reasoning quality, independent real sessions for every supported agent, full platform combinations and PyPI publishing remain distinct from source feature preservation.

## Live database qualification

Both Neo4j (5.26 community image, digest recorded in live-graphdb-receipt.json) and FalkorDB (digest recorded in the same receipt) passed local loopback-only tests. Each received a directed synthetic graph twice, preserving exactly three nodes and two directed edges with correct relationship types and no duplicates. FalkorDB's two existing real-service integration tests also passed. The first FalkorDB integration test invocation hit Windows' pre-existing temporary-directory permissions; the unchanged tests passed after using the established isolated QA temp directory. All disposable test containers were stopped; no user database was used. The current focused documentation/CLI/skill/manifest regression suite passed 129 tests. All 30 optional groups are documented, and relative links in 38 documentation files were verified.

## Semantic provider contracts

See [the additional provider parity audit](provider-parity.md) for 362 tests per engine, eight matching real SDK wire contracts against a synthetic loopback service, real local model limitations and additional agent host evidence.
