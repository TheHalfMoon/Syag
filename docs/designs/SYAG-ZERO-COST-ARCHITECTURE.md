# Syag 2.0 Zero-Cost Architecture & Commercial Sustainability Policy

**Status**: Candidate Policy & Deferred Commercial Scope (`feat/morize-graph-evidence`)
**Foundational Policy**: [ZERO_COST.md](../ZERO_COST.md), [COMMERCIAL-BOUNDARY.md](COMMERCIAL-BOUNDARY.md)
**Related Decisions**: [SYAG-TECHNICAL-DECISIONS.md](SYAG-TECHNICAL-DECISIONS.md) (`ADR-010`, `ADR-012`)

---

## 1. Core Architectural Invariant

Every user and any future subscriber executes Syag computation, storage, search, project memory, context compilation, and MCP serving **all locally on customer-owned hardware**. Scaling subscriber count creates zero mandatory founder-funded cloud compute, storage, database, vector index, inference, signing gateway, or telemetry costs (`$0.00/subscriber-month` marginal infrastructure cost).

---

## 2. Structural Cost Elimination vs. Ordinary Business Obligations

### 2.1 Prohibited Mandatory Founder Infrastructure (`$0.00` Infrastructure Bound)
The architecture prohibits any feature requiring the founder or The Halfmoon Company to host, meter, or subsidize:
1. Cloud application servers, Kubernetes clusters, serverless signing functions, or hosted inference endpoints.
2. Hosted graph databases (`Neo4j Aura`, `FalkorDB Cloud`, `Neptune`) or managed vector SaaS (`Pinecone`, `Qdrant Cloud`, `Weaviate Cloud`).
3. Shared founder LLM API keys, inference proxies, or token resale gateways.
4. Telemetry ingestion pipelines, analytics SaaS, or mandatory login/account/license-signing servers for local CLI/MCP operation.
5. Paid cloud CI minutes for routine qualification tests that run locally inside reproducible offline namespaces.

### 2.2 Explicit Non-Infrastructure Commercial Obligations (Kept Separate)
Consistent with [ZERO_COST.md](../ZERO_COST.md), zero-infrastructure engineering does not eliminate standard commercial and operating obligations:
* Payment processing / Merchant-of-Record (MoR) transaction fees (percentage + fixed fee per paid sale).
* Applicable sales taxes, VAT, GST, and statutory corporate/income taxes (indirect customer tax collection handled by the selected MoR).
* Customer refunds, chargebacks, and dispute handling.
* Founder hardware, electricity, local internet connection, and workstation maintenance.
* Asynchronous customer support, documentation, and issue triage.

---

## 3. Execution Tiers: Core, Optional Local AI, and Optional BYO Cloud

| Capability Tier | Network Required? | Credentials Required? | Founder Infrastructure Cost | Description & Target Users |
| :--- | :--- | :--- | :--- | :--- |
| **Tier 0: Deterministic Local Core (`Apache-2.0`)** | Zero for CLI core today; zero across MCP after `M0H` `gh` gating | None (`SYAG_BACKEND=none`) | `$0.00` | AST indexing (plus gated SCIP ingestion), lexical search, graph traversal, bounded context output, local work memory, and MCP server (`syag-mcp` / `python -m syag.serve`; note `gh`-dependent PR tools remain registered in frozen `M0` until post-`M0` hardening `M0H` filters and refuses them when `SYAG_OFFLINE=1`). |
| **Tier 1: Optional Local AI Models (User Hardware)** | Initial one-time model pull by user (offline afterward) | None | `$0.00` | User-managed local `Ollama` (`127.0.0.1`) or future gated offline ONNX models; never required for deterministic behavior. |
| **Tier 2: Optional BYO Provider / Agent Subscription** | User-initiated HTTPS | User API key or official authorized agent subscription | `$0.00` | Syag supplies structured repository context to the user's coding agent, reducing repeated broad file reads. |

---

## 4. Open-Core Commercial Boundary & Deferred `M6` Candidate Model

### 4.1 Preservation of Existing Open-Source Rights
* Core repository `TheHalfMoon/Syag` remains licensed under **Apache License 2.0**, with upstream Graphify **MIT** attribution preserved in `LICENSE-MIT`, `NOTICE`, and `SOURCE_PROVENANCE.md`. Zero capabilities currently present in open-source Syag are removed or restricted retroactively.
* **Strict Exclusion Check**: `nxpatterns/gitnexus@82007f2e` (`PolyForm-Noncommercial-1.0.0`) and any restricted or private source code without verified transfer permission MUST NOT enter public Syag or any commercial bundle ([SYAG-SOURCE-ACQUISITION-FINAL.md](SYAG-SOURCE-ACQUISITION-FINAL.md)).

### 4.2 Deferred Commercial Packaging Model (`M6` — Unauthorized Until Separately Approved)
Per [README.md](../../README.md) (`No paid plan, signup, or hosted service is offered at this stage`) and [COMMERCIAL-BOUNDARY.md](COMMERCIAL-BOUNDARY.md) (`Validate demand and terms before implementing enforcement`, `No payment setup until separately authorized`), `M6` remains **deferred and unimplemented**. A future commercial release would package optional Pro distributions or convenience bundles for subscribers without restricting Apache-2.0 OSS capabilities. Prior to any commercial build, an authorized feasibility gate MUST satisfy [COMMERCIAL-BOUNDARY.md](COMMERCIAL-BOUNDARY.md) lines 16–20 and evaluate non-hosted mechanisms compliant with [ZERO_COST.md](../ZERO_COST.md):

| Candidate Choice (`COMMERCIAL-BOUNDARY.md`) | Infrastructure Impact | Constraints & Failure/Revocation Semantics Required Before `M6` Auth |
| :--- | :--- | :--- |
| **Candidate A (Primary): Distribution-Time Gating (MoR Digital Download / Private Repo Benefit, e.g., `Polar.sh` Pending Eligibility Verification)** | Zero runtime signing server, client polling, or client keypair needed (`$0.00`) | Gates subscriber access to signed Pro wheels/artifacts via customer portal at purchase/upgrade time. Never embeds private signing keys in clients, never runs a founder-hosted online lease signer, and adds zero runtime network phone-home. Customer portal handles cancellation and halts future artifact downloads at the portal level while existing OSS core remains unaffected offline. |
| **Candidate B (Enterprise Option): Release-Time Offline Signed Certificates** | Zero runtime endpoint; manual/offline release signing only | Static long-lived entitlement file signed at release/invoice time (e.g., annual term), manually renewed by enterprise administrators. Requires explicit expiry window, persistent UTC wall-clock comparison with a documented `24h` backward-skew tolerance (never relying on ephemeral per-boot monotonic timers), 14-day grace notice prior to non-blocking warning, and explicit refund/non-renewal terms before authorization ([ZERO_COST.md](../ZERO_COST.md) lines 31–33). *(Pruned prior `Candidate C` unauthenticated periodic runtime polling because `3 req/s` throttling and local timestamp caches violate offline operation and [COMMERCIAL-BOUNDARY.md](COMMERCIAL-BOUNDARY.md) line 16.)* |

---

## 5. Open-Source Zero-Cost CI Verification Gate (`M0H` Post-`M0` Hardening)

Independent of deferred commercial packaging (`M6`), post-`M0` hardening (`M0H` — authorized via its own post-`M0` review, keeping `scripts/` untouched during `M0`) adds `scripts/verify_zero_cost.py` verifying:
1. **Dependency & Telemetry Audit**: Base `pyproject.toml` and built wheels contain zero SaaS telemetry SDKs (`sentry-sdk`, `posthog`, `datadog`), remote graph DB drivers (`neo4j`, `falkordb`, `pinecone`), or client private signing keys.
2. **Offline Network-Namespace Execution**: Deterministic CLI and `python -m syag.serve` core tools succeed inside Linux `unshare --user --map-root-user --net --mount` with provider keys scrubbed, `SYAG_BACKEND=none`, and `gh` PR tools filtered/refused under `SYAG_OFFLINE=1`.
3. **Graceful Degradation**: Disabling optional extras produces explicit non-fatal diagnostic status rather than crashes or credential prompts.
