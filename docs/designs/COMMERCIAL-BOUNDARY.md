# Commercial boundary — provider feasibility screen
Date: 2026-12-06. Design only, no account creation, transaction or integration performed.

Requirement: no monthly infrastructure expense and no maintainer-funded compute, inference or storage per subscriber. Merchant-of-record fees are paid from revenue, not zero total business costs. A paid product must not remove existing Apache/MIT redistribution rights. Keep a single Syag identity, with official distribution/update/support or separately licensed original value as a possible subscription. Validate demand and terms before implementing enforcement.

| Provider | Finding | Decision |
|---|---|---|
| Polar | Starter plan is described as free; customer-portal license activate/validate/deactivate endpoints are documented. | First candidate for a no-Syag-server pilot, subject to exact seller eligibility, fees, endpoint limits, credential handling and terms. |
| Paddle | Public checkout price 5% + USD 0.50 and no monthly fee stated. | Alternative MoR; verify seller onboarding/payout and entitlement delivery without a paid backend. |
| Lemon Squeezy | New users and stores closed Nov 16, 2026; payment processing ends Mar 31, 2027. | Exclude new integration. |
| Stripe Managed Payments | Migration successor; seller eligibility and entitlement/fulfillment not confirmed. | Do not assume available for Saudi sellers. |

Evidence: https://polar.sh/resources/pricing ; https://polar.sh/docs/api-reference/customer-portal/license-keys/validate ; https://www.paddle.com/pricing ; https://www.paddle.com/help/start/intro-to-paddle/which-countries-are-supported-by-paddle ; https://docs.lemonsqueezy.com/migration ; https://www.lemonsqueezy.com/blog/saying-goodbye-to-lemon-squeezy .

Technical choices:
A. Provider handles checkout, distribution and renewals; user explicitly contacts provider's client-facing validation API only when activating or renewing. No embedded merchant API token, no private key in client, no source code or user graph payload sent. Provider response is not automatically a cryptographically verifiable offline entitlement; qualify actual response and caching semantics.
B. Offline signed short-lived entitlement where issuer is separately protected and issuance is provider-managed or manual with no mandatory backend. Verify signature and expiry locally. Manual renewal is not a scalable automated subscription. Never promise immediate offline revocation or tamper-proof local license checks.
C. If neither provider supports secure automated fulfillment without maintainer-funded service, sell official distribution/updates through provider-managed downloads or defer paid enforcement; never hide a server requirement in a free tier with billable overages.

Go/no-go: verify Saudi seller onboarding and payout in writing or in authorized sandbox, confirm current pricing and API limits, demonstrate checkout-to-entitlement-to-renewal/cancel/refund in sandbox, prove absence of embedded seller secrets, local offline behavior and license compatibility. No payment setup until separately authorized.
