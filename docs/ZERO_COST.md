# Local-first commercial cost boundary

Goal: Syag may be sold by subscription without mandatory maintainer-funded
infrastructure or incremental inference, storage, or compute costs per subscriber.
This is an engineering constraint, not a guarantee of zero total business costs.
Hardware, electricity, taxes, refunds, support and transaction fees are distinct.

## Runtime

- Run extraction, graph queries, indexing, memory, visualization and MCP on
  the user's machine. Local inference uses a user-installed runtime.
- Optional remote inference requires explicit configuration and the user's own
  authorized credentials or supported agent subscription. No shared maintainer
  keys, usage subsidy, subscription-token extraction or silent remote fallback.
- Do not require a Syag-hosted API, inference gateway, account database,
  object storage, telemetry collector, or hosted MCP instance for local use.
- Use local build/test execution and free distribution where available. Never
  activate paid CI, overages, or paid infrastructure without explicit approval.

## Future subscriptions (design only; not implemented)

- Paid official distribution, updates, or separately licensed original value
  may use an entitlement model. Existing Apache-2.0 and other applicable
  open-source rights, notices and redistribution permissions remain intact.
- Evaluate payment providers with no mandatory recurring fee, transaction
  charges deducted from revenue, and support for the seller's jurisdiction.
  Do not assume provider eligibility, pricing, or contractual terms.
- Prefer provider-managed subscription and entitlement delivery if available
  without mandatory spend. Consider signed, expiring entitlements verified
  locally with a public key; private signing material must remain separate.
- Offline verification cannot guarantee immediate cancellation or revocation.
  Define expiry, renewal, grace periods, refund handling and failure behavior
  before implementation. Do not claim tamper-proof local licensing.
- Do not make a payment integration, signing service, webhook endpoint, or
  account backend a release dependency until its complete cost and security
  model is verified. No payment or publication action is authorized here.

## Acceptance for new features

1. Document runtime data flow and who bears any optional external charges.
2. Test deterministic paths with network denied and no provider credentials.
3. Verify optional provider failure is explicit or uses a documented local mode.
4. Qualify any subscription design for renewal, expiry and offline behavior,
   license compatibility, privacy, and zero mandatory maintainer spend.
5. Record evidence and limitations; distinguish a design from a tested feature.
