# Stage 6 — Comprehension Test

## What this proposes

Syag 2.0 would add local, revision-aware context retrieval while preserving the existing CLI, formats, integrations, and open-source use. Its journeys cover source-grounded agent queries, stale-result handling, explicitly approved project memory, scoped multi-workspace search, and optional commercial distribution, while keeping deterministic core use offline and independent of models. The plan prioritizes existing Syag code and conditionally evaluates other projects and tools; it describes a derived SQLite index, evidence-bearing observations, scoped memory, deterministic retrieval, and local security boundaries. It also names non-goals, including hosted processing, mandatory services, a full rewrite, and importing restricted code.

## How the existing system works, per this document

The document describes an existing Python CLI and build/update flow that creates a NetworkX-compatible graph, with graph JSON and existing query, explain, path, and affected commands. It identifies existing evidence and direction fields, SCIP ingestion, reflection, validation, serving, and global graph code, but does not explain their current behavior in detail. The implementation plan would first freeze and qualify that baseline, then add richer SCIP evidence, optional local retrieval, separately scoped memory, multi-workspace and document support, agent-host qualification, and a separately gated subscription boundary. Each stage has proposed tests and release gates; the document says no implementation approval has been given.

## Comprehension findings

- **Major — Lines 10, 15, 35–38; confidence classification, source-grounded, revision-aware.** The plan names these properties but does not define their operational meanings. It does not say how confidence classes are assigned or what evidence makes a context pack source-grounded. Expected output semantics are unclear to an implementer.
- **Major — Lines 14–15, 30–32; existing build/update, query/explain/path/affected, committed generation.** The journeys and pipeline rely on existing commands and generation behavior, but the document does not describe their inputs, outputs, or current consistency guarantees. The listed implementation paths identify where behavior may live, but do not explain the baseline contract.
- **Nit — Lines 31, 37; RSS, SLO, RRF, WAL.** These acronyms are not expanded in the document. Surrounding context suggests resource usage, a service target, a ranking method, and a SQLite mode, but a fresh reader cannot confirm the precise meanings or constraints.
- **Major — Lines 15–19 and 31–38; token budget, enrolled roots, user-approved memory, portable context.** The plan states that queries require scope and that memory requires approval, but does not explain how scope is supplied, how an approval is associated with a user or workspace, or what portable context contains. These details affect user journeys and access boundaries.
- **Major — Lines 22–26; donor research and first-party memory research.** Candidate lists and a revision screen are linked, but the “first-party memory research” informing the P0 decision is not linked or identified. A reader cannot determine which material should inform temporal/evidence contracts, or what “private donor details” refers to from this document alone.

## Reviewer status

Stage 6 was completed by a fresh-context GPT-6 Luna child with `fork_turns: "none"`; target read succeeded. This report preserves the child's full paraphrases and findings.
