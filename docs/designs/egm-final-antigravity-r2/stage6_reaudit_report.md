# EGM Stage 6 Re-Audit Report (Cycle 2.1): Comprehension Test (Strict No-Context Isolation)

**Target Document**: `D:\Syag-morize-evidence\docs\designs\SYAG-MASTER-PLAN-FINAL.md` (`FeatureRange`: `1..91`; `DetailedRange`: `92..114`)
**Audited Revision**: Frozen commit `4ed88e53b41953a673f5ae37aee3d151d5f234cf` (`feat/morize-graph-evidence`)
**Model**: `pro` (`egm-comprehension`, conversation `a909d99a-c4a5-4271-810c-e63587e4957b`)
**Isolation**: `SYAG-MASTER-PLAN-FINAL.md` + `agents/comprehension.md` ONLY (zero `GoldfishContext`, zero companion specs, zero standards, zero source code reads).

---

## Paraphrase: Feature Design

### How the existing system works, per this document
Syag (`TheHalfMoon/Syag`, `Apache-2.0`) is a local-first Python CLI (`syag`) and MCP server (`syag-mcp` / `python -m syag.serve`) derived from `Graphify-Labs/graphify` (`MIT`/`NOTICE`), shipping `13` MCP tools over `stdio` or Streamable HTTP without a `syag serve` subcommand yet (`L15`). It parses code via Tree-sitter ASTs and persists an atomic NetworkX graph (`os.replace` without `os.fsync()`) to `syag-out/graph.json` alongside `syag-out/manifest.json` under an advisory rebuild lock, while also bundling local PDF/Office extraction, URL/Q&A saving, experiential decay memory sidecars, `24` host skill/hook installers, git hooks, symlink/`512 MiB` guards, secret redaction, and disabled-by-default query logging (`L18`–`L19`, `L86`). `PR #12` adds optional edge-evidence display on explain queries, `ZERO_COST.md` policy commitments, and Syag 2.0 plans on top of `main` (`L20`). Observed gaps in the current system include 1-based line emissions without UTF-8 byte spans, an unwired SCIP JSON skeleton, cold-load memory pressure around `200k` nodes, unguarded home-directory skill checks and GitHub PR MCP tools under offline execution, and missing Windows NTFS reparse-point tests (`L21`).

### What this proposes
Before modifying any existing retrieval, storage, or extraction code, the plan authorizes an offline empirical baseline (`M0`: online corpus/wheelhouse freeze `M0A` plus isolated offline measurement `M0B`) comparing `main`, `PR #12`, `Graphify`, and `ripgrep` across symbol span accuracy (`Tier S`/`Tier L`), top-10 retrieval and citation grounding (`Recall@10`, `grounding_validity_precision`), and `100k`-module scale (`L01`) (`L25`, `L37`, `L51`–`L59`). Using those measured triggers, it proposes selecting at most one engine milestone—Tree-sitter byte spans/module-scope/deduplication (`M1a`, conditionally `M1b`), `serve.py` profiling and unified SQLite FTS5 + RRF reads (`M2a`, conditionally `M2c`), or progressive AST-windowed `ContextPackV1` compilation (`M2b`)—while keeping core execution offline at `$0.00/subscriber-month` founder infrastructure cost (`L27`, `L39`–`L40`, `L64`–`L67`, `L82`). Cross-cutting Tier-0 security and offline-hygiene fixes (`M0H`) are isolated onto an independent post-`M0` track, while memory (`M3`), `--repos` filtering (`M4a`), opt-in docs (`M4b`), host config writers (`M5`), commercial bundles (`M6`), and optional CPU vectors (`M7`) remain gated behind separate empirical deficit evidence and standalone RFCs (`L28`–`L32`, `L38`, `L41`–`L42`, `L87`).

## Paraphrase: Detailed Implementation Plan

Immediate execution authorization covers `M0` (`M0A` + `M0B`) only, restricting writes to four artifacts under `docs/qualification/` (`v3-m0-corpus.json`, `v3-m0-baseline.json`, `v3-m0-source-intake.md`, `v3-m0-decision.md`) with zero changes to tracked source, tests, or design files (`L96`). In `M0A`, an operator exports snapshots of `main` and `PR #12`, clones four pinned repositories plus `Graphify`, caches offline Python wheels, and uses pinned `scip-python`, `scip-typescript`, and `scip.proto` tools to sample and dual-adjudicate `k = 40` questions, `k = 200` symbol occurrences, and `k = 20` negative audit scopes (`L98`–`L101`). In `M0B`, an ephemeral `$SCRATCH/runner.py` harness on native Linux/WSL2 ext4 runs inside `env -i` and an isolated user/network/mount namespace to install offline from the wheelhouse, execute synthetic fixtures (`P01`–`C01`), offline pytest suites, security selectors, `Tier S`/`Tier L` accuracy scoring, and comparator baselines (`L96`, `L102`–`L105`). Finally, Section 5 walks an ordered four-branch decision tree (`Branch 1: M1a/M1b` -> `Branch 2: M2a/M2c` -> `Branch 3: M2b` -> `Branch 4: NONE`) to choose at most one next engine milestone in `v3-m0-decision.md`, while `M0H` and `M3`–`M7` proceed only through separate readiness or demand gates (`L107`–`L114`).

---

## Findings (Severity-Ranked)

### Major

1. **[Major] Conflicting `M2a -> M2b` milestone transition rules and `grounding_validity_precision` targets** (`L40`, `L55`–`L57`, `L65`, `L109`–`L112`): Branch 2 (`L111`) lacks explicit post-`M2a` re-evaluation wording before Branch 3 (`M2b`), and `L55` (`Class R` non-inferior) vs `L56` (`Class P` requires `>= 0.98` from `M2a`) conflict conceptually with `M2b` owning citation grounding.
2. **[Major] Unspecified baseline subject (`main` vs `PR #12`) governing `M0B` decision-tree evaluation** (`L4`, `L20`, `L25`, `L55`, `L99`, `L104`, `L109`–`L113`), plus undefined `doc_freeze_sha` in `L99`.
3. **[Major] Mount-namespace `$SCRATCH` vs `tmpfs`-over-`$HOME` path contradiction** (`L96`, `L103`): inside `unshare`, `$SCRATCH/runner.py` is shadowed by `tmpfs` over real `$HOME` and reached via `/var/tmp/syag-m0/runner.py`.
4. **[Major] Undefined decision-tree parameters, metrics, and fixture applicability**: `(TS precedes Py)`, `negative_call_fps` (`M1a -> M1b` residual), `topical_citation_precision`, `pack_p95_ms`, and `B01` role vs unbuilt `ContextPackV1` (`L51`–`L59`, `L101`, `L104`, `L110`).
5. **[Major] Unexplained project milestones, threat/candidate codes, and institutional shorthand in standalone view**: `M4a`, `Candidate A/C`, `TH-1`, `reflect.py`, `3x8`, `7` target surfaces (`L41`, `L66`, `L76`, `L78`–`L80`, `L114`).
6. **[Major] Incomplete standalone explanations of LLM semantic passes/`semantic_hash`/`--no-cluster` schema, `ContextPackV1`/`bfs`/windowing, and `M1a` evidence folding** (`L15`–`L20`, `L39`–`L40`, `L48`, `L65`, `L73`, `L75`, `L87`, `L110`, `L112`).

### Nits

1. **[Nit] Unexpanded niche tool/protocol references (`SCIP`, `LadybugDB`, `gitnexus`)** (`L21`, `L30`–`L31`, `L40`, `L49`, `L71`–`L72`, `L88`, `L101`).
2. **[Nit] Apparent contradiction between "disabled-by-default query logging" and `SYAG_QUERY_LOG_DISABLE=1`** (`L19`, `L86`, `L103`).
3. **[Nit] Minor unexplained operational/code terms (`_check_skill_version`, `global graph lock`, `actionable_file_count`, `syag/build.py:268,285,2484-2536`)** (`L19`, `L21`, `L38`, `L41`, `L77`, `L87`, `L104`, `L110`, `L114`).
4. **[Nit] Historical audit jargon (`trigram index blowups`) in `L21`**.
5. **[Nit] Forward references in Header & §1.2 (`L6`, `L30`, `L32`)**.

## Stage 6 Re-Audit Verdict

**Verdict: `NEEDS REVISION` (`0 Blockers | 6 Majors | 5 Nits`)** — `0` Blockers (`Feature Design` `L1..91` and `Detailed Implementation Plan` `L92..114` are coherent and fully paraphrasable; Cycle 2's 3 Comprehension Blockers are resolved).
