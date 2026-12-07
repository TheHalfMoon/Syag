# Consolidated EGM Review — Syag 2.0 Master Plan

Target: `docs/designs/SYAG-MASTER-PLAN-V2.md` (frozen draft `aad7f20`)
Execution: uninterrupted; all five review stages completed. Each reviewer ran in a fresh context with `fork_turns: "none"` using GPT-6 Luna. Findings below are review actions, not approval. The source plan was not edited.

## Prioritized actions

### 🔴 Blocker

1. **Define implementation boundaries and settle key designs before execution.** For every milestone, provide repository-relative create/modify/delete boundaries and sequence. Resolve the M1–M5 choices that presently force implementer invention: SCIP protocol/indexer and occurrence scope; SQLite schema/migrations/generation pointer; FTS behavior; context-pack and CLI/MCP contracts; memory transitions/export; workspace identity/scope. Specify compatibility and error behavior. (Stage 9)

### 🟡 Major

2. **Narrow the first deliverable to one measured gap.** The roadmap currently combines SCIP parity, a second retrieval index, optional vectors, temporal memory, multi-workspace isolation, rich-document parsing, multiple hosts, commercial entitlements, and platform qualification. Select the smallest measured parity or retrieval gap; retain the other milestones as conditional proposals until evidence supports them. (Stages 5, 8)

3. **Prove the need for new storage and retrieval before adding them.** Compare the current `syag/serve.py` trigram/token retrieval and graph path against the proposed SQLite projection on representative corpora. Define the evidence threshold that justifies additional storage. Reuse existing graph/query/evidence and `syag/cache.py`/`syag/paths.py`/`syag/security.py` primitives where they fit. (Stages 5, 8, 9)

4. **Define measurable success and executable checks.** The opening terms “small,” “relevant,” “source-grounded,” and “revision-aware” lack operational measures. Add baseline corpus, metrics, protocol, and expected results. Convert each milestone’s test categories into fixture/setup/assertion cases and pass/fail criteria, including interrupted migration, stale evidence, offline operation, and host compatibility. (Stages 6, 7, 9)

5. **Map existing evidence and memory behavior into new contracts.** Reuse `syag/build.py` edge evidence/direction handling, `syag/evidence.py` provenance rendering, `syag/ingest.py` save-result format, `syag/reflect.py` derived work-memory behavior, and `syag/global_graph.py` registry where applicable. Specify adapters, migration/read-only treatment, and boundaries so new authority does not duplicate existing data. (Stages 5, 8, 9)

6. **Define high-impact failure, privacy, and authority semantics.** Specify user/workspace scope, approval actor and consent checks, memory transitions, conflict handling, retention/deletion/export, provider outage/expiry behavior, and recovery for interrupted rebuilds. Link each stated invariant to concrete acceptance/security cases. (Stages 6, 7, 9)

7. **Make milestones independently stoppable.** Give each milestone a buildable deliverable, required checks, dependency order, stop rule, and usable-repository condition. Define qualification receipts and whether unavailable platforms block a release claim or the release itself. (Stage 9)

8. **Keep commercial work behind a feasibility gate.** Treat M6 first as design/feasibility with explicit outputs. Verify seller eligibility, provider terms, fulfillment, and full entitlement lifecycle before enforcement; specify local behavior for expiry, renewal, cancellation, refund, clock rollback, and outage. Preserve OSS functionality. (Stage 9)

9. **Improve high-density requirement presentation and terminology.** Separate limits, filesystem safety, execution, and authority requirements; split milestone tasks into deliverables/constraints/gates; define acronyms and terms at first use or in a linked glossary. Clarify scope language in subscription and platform qualification sections. (Stages 7, 9)

### 🟢 Nit

10. **Clarify source-screen wording and language order.** Describe remote HEAD screening as a dated snapshot and require exact pinned revision/license-file evidence at adoption. Name initial indexer languages and criteria for adding later languages. (Stages 7, 9)

11. **Move milestone-specific threat/test inventories into linked phase plans.** Keep the master plan focused on architecture boundaries and data flow once a milestone is selected. (Stages 5, 8)

12. **Tighten remaining prose.** Split dense source-candidate and architecture sentences; define “Python-first,” “parity,” “small PR,” “fresh review,” and platform qualification evidence. (Stages 7, 9)

## Traceability matrix

| Raw finding | Stage report | Consolidated action |
|---|---|---|
| Scope combines M0–M7 platform capabilities before a measured first gap | Stage 5 Zoom-Out; Stage 8 Zoom-Out | 2 |
| New SQLite projection and retrieval path may duplicate current serving behavior without measured failure | Stage 5 Zoom-Out; Stage 8 Zoom-Out | 3 |
| Existing graph/evidence, cache, atomic path, security, memory, and global graph behavior should be reused or mapped explicitly | Stage 5 Zoom-Out; Stage 8 Zoom-Out; Stage 9 Codebase Details | 3, 5 |
| Master plan carries milestone-level threat cases, operational details, and large test inventories | Stage 5 Zoom-Out; Stage 8 Zoom-Out | 11 |
| Confidence/source-grounded/revision-aware, token/scope/memory/export terms insufficiently defined | Stage 6 Comprehension | 4, 6 |
| Existing command and generation contracts are not described enough for a fresh implementer | Stage 6 Comprehension | 3, 5 |
| RSS/SLO/RRF/WAL and other terms/acronyms are undefined | Stage 6 Comprehension; Stage 9 Style | 9, 12 |
| First-party memory research and private donor details are not identified | Stage 6 Comprehension | 5, 10 |
| No measurable success criteria for retrieval quality, latency, revision correctness, and budget | Stage 7 Design | 4 |
| Alternatives are listed but trade-offs/rejection rationale and evidence thresholds are incomplete | Stage 7 Design; Stage 7 Structural; Stage 8 Zoom-Out | 2, 3 |
| Feature slice lacks explicit risk/mitigation traceability and failure verification | Stage 7 Structural; Stage 7 Design | 6 |
| “Decision matrix” is a prioritized candidate list; remote HEAD wording overstates reproducibility | Stage 7 Structural; Stage 7 Design | 10 |
| Dense prose and mixed sentence inventories reduce scanability | Stage 7 Style; Stage 9 Style | 9, 12 |
| No milestone file boundaries; create/modify/delete actions and sequence are not specified | Stage 9 Readiness; Stage 9 Codebase Details | 1 |
| Key M1–M5 technical contracts, compatibility, and error behavior remain undecided | Stage 9 Readiness | 1 |
| Test categories lack concrete executable cases and expected assertions | Stage 9 Readiness | 4 |
| No buildable milestone checkpoints with pass/fail and stop conditions | Stage 9 Readiness | 7 |
| Optional FTS/vector fallback and degraded behavior are unspecified | Stage 9 Readiness | 1, 6 |
| Memory authorization, transitions, conflicts, deletion, retention, and recovery are unspecified | Stage 9 Readiness; Stage 9 Codebase Details | 5, 6 |
| Host/platform qualifications lack evidence receipts and release-blocking criteria | Stage 9 Readiness; Stage 9 Style | 7, 9 |
| M6 combines unverified commercial alternatives with entitlement behavior | Stage 9 Readiness; Stage 9 Style | 8, 9 |
| Language qualification order, metrics, “small PR,” “parity,” and “fresh review” are imprecise | Stage 9 Readiness; Stage 9 Style | 10, 12 |

## Stage outcomes and limitations

- **Stage 5:** Zoom-Out returned three findings (two Major, one Nit); Inventive Catalyst returned “No false compromise detected.”
- **Stage 6:** Comprehension reviewer returned five findings, including undefined output semantics and underspecified scope/memory flows.
- **Stage 7:** Design, Structural, and Style reviewers completed. Findings are preserved verbatim in `critic_report.md`.
- **Stage 8:** Zoom-Out found the broad scope and duplicate-index risk remain; no Blocker found.
- **Stage 9:** Readiness, Codebase Details, and Style reviewers completed. Readiness found two Blockers and seven Major findings; codebase and style findings are preserved in `implementation_readiness_report.md`.

`syag-out/wiki/index.md` was absent, so reviewers used direct scoped reads/searches of relevant public Syag code. No web access, code changes, commits, or external actions occurred. The report does not approve implementation; the source draft remains explicitly unapproved.
