# Follow-up release qualification

Engine revision 874e10ed80b75ebd20a10924c09d23486d56cec2. Reference revision is recorded in the receipt. No production engine or release asset was modified.

## Installation parity

All 24 supported project-scoped installers were executed on both implementations in independently isolated home directories with fresh Git fixtures of the same basename. All 48 commands exited successfully. After product-identity normalization, each paired installation created the same set of project-relative file paths. The contents are not claimed byte-identical: generated skill quoting, source-based package installation guidance and rebranding intentionally differ. This confirms installation topology, not actual model sessions for every host.

## Actual local semantic outputs

Using the same Qwen2.5:3b model digest, same physical document path, explicit context 8192 and seed 42, both engines completed on two synthetic fixtures. Neither fixture produced identical semantic graphs.

| Fixture | Reference nodes / edges | Syag nodes / edges |
| --- | --- | --- |
| Atlas / Beacon / Cedar | 4 / 2 | 3 / 3 |
| Orion / Vega / Lyra | 6 / 2 | 5 / 2 |

The Atlas-to-Beacon call is present in both outputs; the second data-write relation differs and Syag generated an extra reverse relationship. The second fixture shows incorrect entity identification and edge endpoints in both engines. The 3B model is not a reliable semantic oracle. These tests do not show a missing adapter, nor establish accuracy or absolute equivalence. No paid provider was selected.

See [the exact receipt](final-qualification-receipt.json) and [the controlled provider wire audit](provider-parity.md). Both engine adapters matched all eight controlled wire replays; the actual model can still respond differently to rebranded prompt text.

## Actual local agent sessions

On Apple Silicon macOS, the exact installed release was connected to a private Ollama 0.40.21 service using the same Qwen2.5:3b digest. Pi 1.3.0, Claude Code 2.1.330 and Codex each completed a real model-driven MCP query, retrieved the correct login-to-authentication edge and returned it correctly. Pi required explicit direct exposure and EOF on stdin. Codex required scoped approval for query_graph; it retained the read-only sandbox. Claude Code used the loopback Anthropic-compatible endpoint; its client displayed an estimated cost of $0.023514, but requests were served locally, not billed by Anthropic. The initial Codex approval denial and Pi unsuccessful attempts remain part of the test history. These are specific successful model sessions, not universal agent or model qualification.

## PyPI

Twine revalidated both published GitHub distributions; both hashes match the immutable release. The PyPI public endpoint returned 404, the tested environment lacks configured publication credentials, GitHub Actions are disabled and no pypi environment exists. This is an account authorization blocker, not an artifact-build failure. See [publication runbook](pypi-publication.md) for the exact Trusted Publisher account binding, direct verified-artifact route and post-upload verification.

The public release remains a preview. A stable label, PyPI publication and certification of every third-party host or service are not established by the above evidence.

## Additional host contract checks

See [Gemini and Droid host contracts](agent-host-contracts.md) for actual host tool execution with synthetic loopback model responses. These close host-protocol checks, not autonomous model reasoning.

## Stronger local model follow-up

The [Qwen3 semantic comparison](semantic-qwen3.md) matched all six entity labels and four directed relation triples on the two tested fixtures. Full metadata and universal semantic accuracy remain unqualified.
