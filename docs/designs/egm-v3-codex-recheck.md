# Targeted EGM Re-review: Syag V3 and M0

**Review type:** Targeted independent re-review of V3 feature design and the complete M0 execution plan. This is not a new EGM Stages 5–9 cycle and does not imply approval of later phases.

**Frozen revision:** `649fbac7b8eefd68360ccd8a91db0adeeaa2b0e5` (working-tree `HEAD` matched; `git status --short` was empty before this report was created).

## Frozen target and context blobs

Blob hashes resolved from the frozen revision:

| File | Git blob |
|---|---|
| `docs/designs/SYAG-MASTER-PLAN-V3.md` | `aa5886a6e5ebc0bd3e7181ab1446f459f0c7bf2d` |
| `docs/designs/SYAG-M0-EXECUTION.md` | `df1908edab51e34b14ff019b212ebb3e56787499` |
| `docs/designs/SYAG-EGM-REMEDIATION.md` | `4af4865d88850b136971667c64b6d15e873b9c3c` |
| `docs/designs/egm-v2-codex/consolidated_review_report.md` | `56f3820821f4ff0e5184476d3c0a1b82e963eea1` |
| `docs/ZERO_COST.md` | `2a2146d6105c669c962b8c86e10f2d7cf69e2638` |
| `docs/designs/SOURCE-REVISION-SCREEN.md` | `5e747c146ef2c6ffd4579ca42dd8da37ee77f653` |

## Reviewer dispatch and read status

Two actual native child agents were dispatched in parallel using `collaboration.spawn_agent`, `model: gpt-6-luna`, and `fork_turns: "none"`. Both completed and returned results; no same-context substitute was used.

| Reviewer | Required persona and standard | Required target/context read status | Result |
|---|---|---|---|
| `implementation_readiness` | `agents/implementation_readiness.md`; canonical `resources/document_standards/implementation-readiness-standard.md` | Reviewer reported reading persona, standard, full M0, V3, remediation map, V2 consolidated report, zero-cost policy, and source revision screen. | Completed; three M0 Major findings; disposition of V2 findings below. |
| `design_critic` | `agents/design_critic.md`; canonical `resources/document_standards/feature-spec-standard.md` | Reviewer reported reading persona, standard, full V3 and M0, remediation map, V2 consolidated report, zero-cost policy, and source revision screen. | Completed; four M0/V3 Major findings; disposition of V2 findings below. |

Isolation evidence is the native dispatch configuration (`fork_turns: "none"`) and the independent child completions. The integration's caveat remains: this setting isolates parent conversation turns but does not prove that host or project instruction files are excluded. A follow-up message containing a marker was visible to the child that acknowledged it, so that exchange does not establish a stronger isolation result. Model selection is evidenced by the `gpt-6-luna` dispatch argument; no paid model or credit use was requested or reported.

## Consolidated findings

1. **Major — M0 fixture/oracle is not reproducible from the plan alone.** The plan defines fixture categories and expected behavior but does not provide exact fixture bytes, stable expected answer/span/identity labels, or a sufficiently specified labeling/adjudication protocol. Recording the generator source and freezing a manifest are useful controls, but they do not let independent runners recreate the same benchmark oracle. Resolve or explicitly gate the holdout and comparison until deterministic fixtures and labels are fixed. References: `SYAG-M0-EXECUTION.md` lines 11–17, 41–55; reviewers also cited lines 17, 42, 55–60.

2. **Major — Outbound-denial verification is required but its method/evidence is unspecified.** The plan makes verified denial a pass condition and says to block when it cannot be verified, without defining the reproducible verification procedure or evidence record. This leaves a mandatory privacy/offline gate dependent on operator judgment. Reference: `SYAG-M0-EXECUTION.md` lines 38 and 61.

3. **Major — Some decision thresholds leave room for inconsistent decisions.** Numeric precision/recall requirements are present, but “actionable errors” is undefined. The M2 Recall@10 improvement trigger does not specify a minimum sample or uncertainty rule even though Wilson intervals are reported. Reference: `SYAG-M0-EXECUTION.md` lines 58–60.

4. **Major — M0 privacy evidence supports only bounded claims.** Zero observed scope leaks/path escapes/unauthorized egress and outbound denial are specified, but some symlink/reparse cases are conditional on availability. Unavailable cases must remain explicitly unqualified; these checks do not establish a general isolation guarantee. References: `SYAG-M0-EXECUTION.md` lines 38, 49, 60–61.

## V2 finding disposition

The V2 consolidated review recorded two readiness blockers and seven Major actions. Reviewers agreed that the two blockers—settling implementation boundaries/design choices and specifying compatibility/error behavior—are addressed **for M0** by its read-only boundary, sequence, receipts, and stop rules. V3 explicitly defers M1–M7 behind separate reviewed plans. This is a valid scope reduction for M0, not closure of later-phase readiness. References: M0 lines 6–17; V3 lines 41–59 and 71–72.

- **Major 2, narrow the first deliverable:** addressed for M0 through a bounded evidence-based decision and conditional later work.
- **Major 3, prove need for storage/retrieval:** addressed as an M0 comparison gate before product changes; later storage choices remain gated.
- **Major 4, measurable success/executable checks:** partly addressed; metrics, commands, case categories, and gates exist, but fixture/oracle exactness and outbound-denial procedure remain open as above.
- **Major 5, map existing evidence/memory behavior:** addressed for M0's read-only scope; future adapters and authority contracts remain deferred.
- **Major 6, failure/privacy/authority semantics:** partly addressed for this evidence phase, but privacy verification procedure and the limited scope of fixture claims remain material.
- **Major 7, independently stoppable milestones:** addressed for M0 through receipts and stop conditions; later qualification stays conditional.
- **Major 8, commercial feasibility:** gated as a future feasibility phase, not implemented in M0.

The design critic additionally found that architecture alternatives are named in V3 but some rejection evidence and quantitative thresholds remain future-gated. That is acceptable only while the affected phases remain explicitly deferred and are not treated as approved for implementation. The reviewers considered the stated zero-cost constraints consistent with the supplied policy; neither performed cost measurements, license verification, implementation testing, or source-revision revalidation.

## M0 decision

**NO-GO for treating M0 as fully implementation-ready under a zero-decision interpretation.** Before benchmark-based decisions, make the fixture corpus and oracle reproducible, define the required outbound-denial verification evidence, and operationalize the remaining subjective decision criteria (including sample/uncertainty handling). This is a decision about M0 only; it neither approves nor rejects V3's deferred phases.

## Limits

This was a document-only targeted re-review. Reviewers did not execute M0, inspect or modify source code, run tests, verify network denial, rerun external source screening, or audit the prior EGM cycle. The child read-status statements are their reports; the parent verified the resolved paths and frozen blob hashes, not their internal reading process. Host instruction-file exclusion remains unverified. No plan or source file was changed; this report is the sole deliverable.
