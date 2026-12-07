# Syag 2.0 Zero-Cost Architecture & Commercial Sustainability Plan

**Status**: Final Architectural & Commercial Compliance Specification
**Foundational Policy**: [ZERO_COST.md](../ZERO_COST.md), [COMMERCIAL-BOUNDARY.md](COMMERCIAL-BOUNDARY.md)
**Related Decisions**: [SYAG-TECHNICAL-DECISIONS.md](SYAG-TECHNICAL-DECISIONS.md) (`ADR-010`, `ADR-012`)

---

## 1. Core Architectural Invariant

Every subscriber—from **1 subscriber to 1,000,000 subscribers**—executes Syag compute, storage, search, project memory, context compilation, and MCP serving **100% locally on customer-owned hardware**. Scaling subscriber count creates **zero** mandatory founder-funded cloud compute, storage, database, vector index, inference, gateway, or telemetry costs (`\$0.00/subscriber-month` marginal infrastructure cost).

---

## 2. Structural Cost Elimination vs. Normal Business Obligations

### 2.1 Prohibited Mandatory Founder Infrastructure (Cost = `\$0.00`)
The architecture prohibits any feature requiring the founder or The Halfmoon Company to host, meter, or subsidize:
1. Cloud application servers, Kubernetes clusters, or serverless inference endpoints.
2. Hosted graph databases (Neo4j Aura, FalkorDB Cloud, Neptune) or managed vector SaaS (Pinecone, Qdrant Cloud, Weaviate Cloud).
3. Shared founder LLM API keys, inference proxies, or token resale gateways.
4. Telemetry ingestion pipelines, analytics SaaS, or mandatory login/account servers for local CLI/MCP operation.
5. Paid cloud CI minutes for routine per-PR tests that can run locally via documented reproducible commands (public OSS repo GitHub Actions free tier / local qualification remains sufficient).

### 2.2 Explicit Non-Infrastructure Commercial Obligations (Kept Separate)
Consistent with [ZERO_COST.md](../ZERO_COST.md) and owner guidance, zero-infrastructure engineering does **not** eliminate ordinary commerce and operating realities:
* Payment processing / Merchant-of-Record transaction fees (percentage + fixed fee per paid sale, e.g., Polar.sh + Stripe payout fees).
* Applicable sales taxes, VAT, GST, and statutory income/corporate taxes (handled by Merchant of Record for end-customer indirect taxes).
* Customer refunds, chargebacks, and dispute handling.
* Founder hardware, electricity, local internet connection, and developer workstation maintenance.
* Asynchronous customer support, documentation, and issue triage within published SLA bounds.

---

## 3. Execution Tiers: Core, Optional Local AI, and Optional BYO Cloud

| Capability Tier | Network Required? | Credentials Required? | Founder Infra Cost | Description & Target Users |
| :--- | :--- | :--- | :--- | :--- |
| **Tier 0: Deterministic Local Core (`Apache-2.0`)** | Zero (works offline/air-gapped) | None (`SYAG_BACKEND=none`) | `\$0.00` | AST/SCIP graph extraction, SQLite FTS5 + BM25 search, graph traversal, `ContextPackV1` compilation, local project memory, stdio MCP server. |
| **Tier 1: Optional Local AI Models (User Hardware)** | Initial one-time model pull by user (offline afterward) | None | `\$0.00` | Optional local CPU/GPU embeddings (`fastembed`, `sqlite-vec` in `M7`) or local `Ollama` (`127.0.0.1`) for semantic similarity/rationales. Never required for correctness. |
| **Tier 2: Optional BYO Provider / Agent Subscription** | User-initiated HTTPS | User's own API key or official authorized agent subscription (Codex, Claude Code, Antigravity, Gemini CLI) | `\$0.00` | Syag delivers compact `ContextPackV1` over MCP/CLI so the user's existing coding agent or customer-owned key consumes fewer input tokens. |

---

## 4. Open-Core Commercial Boundary & Licensing Compliance

### 4.1 Preservation of Existing Open-Source Rights
* Core repository `TheHalfMoon/Syag` remains licensed under **Apache License 2.0**, with upstream Graphify **MIT** attribution preserved in `LICENSE-MIT`, `NOTICE`, and `SOURCE_PROVENANCE.md` (`LICENSE` lines 1–202, `NOTICE` lines 1–16).
* Every capability currently present in open-source Syag—plus core deterministic M1/M2/M3 local capabilities planned inside this public spec unless explicitly placed in an add-on plugin—remains usable from verified source/wheel under existing open-source terms.
* **Strict Exclusion Check**: `nxpatterns/gitnexus@82007f2e` (PolyForm Noncommercial 1.0.0) and any restricted/private source code without verified transfer permission MUST NOT enter public Syag or commercial Syag bundles ([SYAG-SOURCE-ACQUISITION-FINAL.md](SYAG-SOURCE-ACQUISITION-FINAL.md)).

### 4.2 Private Commercial Distribution Architecture (`M6`)
To offer paid Pro/Team subscriptions sustainably with zero self-hosted servers:

| Component | Zero-Cost Mechanism | Operational Flow & Failure Mode |
| :--- | :--- | :--- |
| **Merchant of Record (MoR)** | **Polar.sh** (powered by Stripe Connect Express) | Polar collects payments, calculates/remits global VAT/GST/sales tax, issues invoices, manages subscriptions/cancellations, and settles payouts directly to Stripe Connect Express (supported for Saudi Arabia entities/individuals). |
| **Delivery Channels** | Polar **File Downloads** + **GitHub Repository Access** benefits | Subscribers receive automated access to versioned signed wheels/archives via Polar Customer Portal and/or private `syag-pro` release repository; zero custom download CDN server hosted by founder. |
| **Online License Verification** | Public unauthenticated endpoints: `POST /v1/customer-portal/license-keys/{activate,validate,deactivate}` | CLI `syag license activate <key>` calls Polar directly from customer's machine using public `organization_id` (no secret merchant token shipped in client!). Rate-limited by Polar (`3 req/s`), sufficient since activation happens once per machine. |
| **Offline & Air-Gapped Grace** | Local **Ed25519 Signed Entitlement Lease** (`~/.syag/license.lease.json`) | Because Polar's standard customer-portal license API does not natively issue standalone offline cryptographic JWTs without validation, `syag license activate` (and an optional tiny stateless signing edge action/release keypair) caches a short-lived signed/hashed machine lease supporting **14-day offline grace** without phone-home—and OSS Core commands (`extract`, `query`, `explain`, `path`, `affected`, `serve`) **never** block offline or check commercial licenses. |
| **Customer Self-Service** | Polar Customer Portal | Users view keys, transfer seats, deactivate old laptops, download invoices, and cancel subscriptions with zero custom auth server maintained by founder. |

---

## 5. Static & Runtime Zero-Cost Verification Gates

Every milestone release must pass three automated checks (`scripts/verify_zero_cost.py` proposed in `M6` / M0 CI):
1. **Dependency & Telemetry Audit**: Inspect `pyproject.toml` and wheel `METADATA` to ensure zero SaaS telemetry SDKs (`sentry-sdk`, `posthog`, `datadog`, `opentelemetry-exporter-otlp`), remote graph clients (`neo4j`, `falkordb`, `pinecone`), or default external API base URLs exist in base requirements.
2. **Offline Network-Namespace Execution**: Run core indexing, incremental update, retrieval, compilation, and test suites under `SYAG_BACKEND=none`, scrubbed API key environment variables, and Linux `unshare --user --map-root-user --net --mount` network denial.
3. **Graceful Degradation Test**: Disable optional extras (`fastembed`, `docling`, `scip-*`, network) and confirm Tier 0 deterministic commands exit `0` with clear diagnostic capability flags rather than tracebacks or credential prompts.
