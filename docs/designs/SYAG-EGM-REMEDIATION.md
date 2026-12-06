# V3 remediation trace (author record, not independent approval)

V2 reviewed target aad7f20a3620e1a988e415821bcb5bcfde5927ac. [Consolidated review](egm-v2-codex/consolidated_review_report.md) preserved at 2c38fc3. Codex Luna authoring retry was stopped after no document writes; this revised candidate was drafted by the coordinating assistant based on the saved EGM findings and scoped code inspection. Independent Luna re-review is required.

Both V2 readiness blockers concern exact file boundaries and unresolved choices. V3 narrows readiness to M0, the evidence-gathering phase. M1-M7 are conditional concepts with preliminary boundaries; exact later schemas, licenses, files and tests remain separate readiness gates. This is scope remediation, not proof that all future implementation details are resolved.

| V2 consolidated action | V3 response | Status before re-review |
|---|---|---|
| 1 Boundaries/choices | V3 Detailed Implementation Plan; M0 sections 1-2 exact actions, sequence and gates | Addressed for M0, later choices deferred |
| 2 Narrow deliverable | V3 section 1, M0 section 4 decision | One measured gap only |
| 3 Need for storage/retrieval | V3 section 3, M0 sections 3-4 | Evidence gate, no new store |
| 4 Metrics and executable checks | V3 section 1, M0 sections 2-4 | Specified, not run |
| 5 Existing evidence/memory contracts | V3 section 2 and conditional contracts; M0 read-only boundary | Mapped, detailed pilot contract pending |
| 6 Failure/privacy/authority | V3 section 4, conditional contracts; M0 R01/S01/E01/B01 and offline gate | Proposed, not verified |
| 7 Independently stoppable phases | V3 phase table, M0 sections 2 and 5 | M0 checkpoint, later gates |
| 8 Commercial feasibility | V3 M6, commercial screen | No implementation, unresolved feasibility |
| 9 Presentation/terms | V3 glossary and decision/phase tables, M0 protocol | Draft addressed |
| 10 Pinned source/language order | V3 section 3/M1, M0 section 5 | TS then Python conditional on rights |
| 11 Separate threat/test inventories | M0 execution spec | Scoped, later tests deferred |
| 12 Precise prose and qualification | V3 review control and M5, M0 receipt | Draft addressed |

Next: fresh native Goldfish review of V3 feature design and full M0 execution plan using gpt-6-luna and canonical personas/standards. Preserve exact target hashes, actual findings, line ranges and missing context. Resolve blockers/majors before approving M0; independently review each later phase. Existing V2 parent report records fresh contexts but host instruction-file isolation was not independently proven. No paid credits purchased, no code or release change.

## Targeted V3 recheck and proposed follow-up
The [actual recheck](egm-v3-codex-recheck.md) on 649fbac completed two native GPT-6-Luna reviewers. Both original blockers addressed for M0 only; four deduplicated Major findings remain. M0 NO-GO. [Reproducibility contract](SYAG-M0-REPRODUCIBILITY.md) proposes exact synthetic source bytes and selectors, an independently frozen representative oracle before M0B, a concrete namespace-denial preflight, fixed minimum-sample and paired uncertainty rules, and explicit unavailable privacy cases. Also corrected --out graph path to <out>/syag-out/graph.json per syag/cli.py. These are draft repairs, not independently accepted. Representative corpus is not yet frozen, egress preflight not run, benchmarks not run. Re-review amended exact revision before M0A execution; no approval for M0B until independent manifest and isolation evidence gate.
