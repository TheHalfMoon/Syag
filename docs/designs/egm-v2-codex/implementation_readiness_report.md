# Stage 9 — Implementation Readiness Review

## egm-implementation-readiness — raw findings

- **Blocker — M0–M7, lines 42–65.** No exact repository-relative file boundary is given for any milestone. Add per-milestone create/modify/delete lists, with generated-output globs only where filenames cannot be known.
- **Blocker — M1–M5, lines 46–59.** Key design choices remain open: SCIP protocol/indexer versions and occurrence fields; SQLite schema, migration, and generation-pointer behavior; FTS tokenization and query semantics; context-pack and CLI/MCP request/response schemas; memory transitions and export/import; multi-workspace identity and scope. Specify choices, errors, and compatibility behavior before implementation.
- **Major — M0–M7 and acceptance targets, lines 42–73.** Verification is mostly test categories and aggregate targets, not executable cases/assertions. Define fixtures, setup, expected outputs, and failure measures for each milestone, including baseline fixtures, migration recovery, stale evidence, offline behavior, and host compatibility.
- **Major — M0–M7; phase/checkpoint standard.** No stable, buildable checkpoints with explicit deliverable and pass/fail criteria ensure the repository remains usable if work stops after each milestone. Add phase outputs, checks, dependencies, and stop rules.
- **Major — M2, lines 49–50.** Optional retrieval fallback is unclear: detection of missing FTS5, retained query/result contract, user-visible reduced capability, and vector model/version/cache/failure behavior are unspecified.
- **Major — M3, lines 52–53.** Memory state transitions, approval authorization boundary, conflict inputs, backup/export deletion semantics, retention, and recovery are undefined.
- **Major — M5–M7, lines 58–65.** Platform qualification relies on “where installed/authorized” without defining evidence, claims, or which unavailable platforms block release. Define qualification matrix and receipts.
- **Major — M6, line 62.** M6 mixes alternative commercial designs and prescribed entitlement behavior while provider selection, seller eligibility, and fulfillment remain unverified. Treat it as a feasibility/design phase with explicit outputs and a stop gate. Define local behavior for expiry, renewal, cancellation, refund, clock rollback, and outage before enforcement.
- **Nit — M1, line 47.** “Start TS/Python then Go/Java/Rust based on usable local indexers” leaves language order and “usable” to implementers. Name first languages and qualification criteria, or defer later languages.

Reviewer read the assigned materials. No approval inference.

## egm-codebase-details — raw findings

Read persona, standard, target Detailed Plan, and all four context documents. `syag-out/wiki/index.md` was absent. No edits.

- **Major — Detailed Plan §§M0–M7, Risks/rollback, acceptance targets.** No exact per-milestone repository-relative Create/Modify/Delete boundaries or file-by-file sequence. M0 lists existing files but not their change status. Later tasks name features without assigning modules/schemas/migrations/CLI/MCP files, ownership, or explicit actions. Test examples do not map to test/infrastructure paths or checkpoints. The persona requests reporting the absent Create/Modify/Delete marking once, not for every path.
- **Major — Architecture, M2–M4.** Reuse is broad but omits concrete APIs that affect implementation. `syag/serve.py` has in-memory token/trigram search, query scoring, graph context caching, and MCP tools; `syag/cli.py` implements query/explain/path/affected and stale-source pruning. M2’s “baseline ripgrep and existing query” does not say what APIs or CLI/MCP compatibility to retain/extend, or how opt-in capabilities are wired. `syag/paths.py` has atomic JSON/text writes and arc-direction restoration; `syag/security.py` has graph size checks. New SQLite generation/migration/recovery work does not specify reuse of these safety/atomicity primitives. Exact modules and integration boundaries are needed to avoid duplicate infrastructure and implementation choices.
- **Major — M3.** `syag/reflect.py` is a deterministic derived work-memory reader for `save-result` markdown, computes useful/dead_end/corrected signals with 30-day half-life and two-result corroboration, and writes a learning sidecar/LESSONS artifact. `syag/ingest.py` owns the current save-result/YAML format. The plan calls these derived inputs only, not authority, but leaves open which fields/outcomes map into new assertions/evidence, whether prior memory docs migrate or remain read-only, and how sidecar/learning overlay stays separate.
- **Codebase facts:** `syag/scip_ingest.py` is a simplified SCIP JSON skeleton, not official protobuf, and is not CLI-wired; M1 correctly recognizes this gap but lacks module/API and adapter/indexer path. `syag/build.py` preserves multiple edge observations with `edge_evidence`/`also_seen`, direction markers, and merge behavior; `syag/evidence.py` renders stored evidence as unverified provenance. `syag/global_graph.py` has an opt-in global registry, repo tags, source-hash skip, namespace prefixing, atomic saves. `syag/cache.py` has content-hash/stat/semantic caching; M2 does not specify coordination/invalidation with it. `pyproject.toml` has optional dependency groups; no project FTS/SQLite/vector package was found. All M0-listed paths exist.
- No Blocker/contradiction found in inspected claims. Context boundaries are consistent.

## egm-style — raw findings

- **Major — Lines 31–38, “5. Data and semantics”.** These paragraphs compress requirements into semicolon-separated clauses and mix resource limits, atomic generation behavior, filesystem threat cases, extraction, and executable authorization. Split by topic and use one requirement per bullet/sentence.
- **Major — Lines 35–37.** Terms are not consistently defined for a fresh reader: `revision_id`, dirty snapshot digest, RRF, generation, context pack, classification, and `EXTRACTED/INFERRED/...`. Define terms at first use or link a glossary/schema.
- **Major — Lines 43, 47, 50, 53, 56, 59, 62, 65, 76–77.** Milestones mix actions, constraints, tests, and gates in comma/semicolon task inventories, obscuring required deliverables versus examples/deferred work. Use deliverable, constraint, and gate bullets. Line 47 particularly chains ingestion, roles/ranges, validation, sequencing, edge semantics, CLI/MCP, tests, and gate.
- **Major — Line 62.** Subscription requirements and caveats obscure decision sequence. Separate provider verification, entitlement design, OSS behavior, and go/no-go checks while retaining relevant caveats.
- **Nit — Line 59.** “actual fresh sessions” and “where installed/authorized” are imprecise; define qualifying evidence and distinguish unavailable from untested hosts.
- **Nit — Lines 68–70.** “exact reference,” Recall@10, citation precision, MRR, nDCG, midrange hardware, and 100k files lack protocol detail. Add metric glossary or corpus/host/measurement protocol; “All existing deterministic fixtures pass” is clearer than “100% … remain passing.”
- **Nit — Line 76.** Define “Python-first” and the referent for “parity.”
- **Nit — Line 77.** Define “small PR” or remove “small”; name the required independent review artifact/process instead of “fresh review.”
- No Blocker. Reads succeeded; no approval inference.

## Reviewer status

Three fresh-context GPT-6 Luna reviewers (`fork_turns: "none"`) completed. No edits were made.
