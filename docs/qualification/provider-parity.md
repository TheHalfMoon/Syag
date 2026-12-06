# Semantic provider and agent protocol parity

This supplements [local product parity](local-parity.md). The actual released engine is unchanged.

## Provider contract qualification

The same thirteen backend/semantic-parser/registry/Google Workspace/transcription test modules ran against the exact reference checkout and Syag with the same dependencies, cleared provider environment and dedicated temporary directories. Both passed 362 tests, with no unexpected failures.

A second differential audit used actual installed SDK clients, a synthetic Markdown document and a private loopback HTTP server. External socket connections from the probe were rejected; all keys were dummy values. The complete request body and parsed result were equal after normalizing only the product-name spelling in text for all eight tested backends:

- OpenAI, Gemini, Kimi, DeepSeek (chat completions)
- Anthropic Claude (messages)
- Azure OpenAI (deployment chat completions)
- AWS Bedrock (Converse)
- Ollama (native chat)

Ollama's default automatic context size differed by two tokens (19,511 versus 19,509) due to the rebranded prompt length. With the same explicit context size and seed, the wire request and result matched. The first replay harness did not implement the native Ollama reply schema; the corrected harness passed all eight. This is real SDK/protocol qualification against a synthetic service, not a live qualification of paid APIs or their models.

Reproduce from a clean checkout with the shared dependencies:

    python scripts/verify_provider_parity.py --reference-root /path/to/reference --reference-module <reference_package> --output /path/to/new/receipt

The exact receipt is in [provider-parity-receipt.json](provider-parity-receipt.json).

## Local model comparison

The same actual local Ollama Qwen2.5:3b model digest processed the same physical synthetic document with seed 42 on both engines. Both calls returned nonempty semantic graphs; the reference returned four nodes and two edges, and Syag three nodes and three edges. They did not produce identical semantic graphs. Both recognized the Atlas-to-Beacon call; their Beacon/Cedar relation and attribution differed. The brand rename and automatic context sizing change inputs, and real model output is not certified deterministic or accurate. The wire replay demonstrates that the adapter itself preserves the reference contract when settings and response are controlled. No paid provider was used.

## Additional real agent hosts

- Gemini CLI 0.38.1: real local MCP connection displayed Connected, after registration in an isolated user configuration.
- Pi 1.3.0: native MCP discovery displayed connected and all 13 tool names, plus resource support. The installed Syag package's native Pi guard registered through Pi's own package manager, appeared in the package list, resolved to the installed package directory and uninstalled successfully. Actual guard invocation during an inference session was not part of this test.
- Droid 0.144.2: its actual CLI added and listed the local Syag MCP server as enabled. This is registration evidence only, not a tool call or model session.

All host tests used disposable local settings and synthetic graphs, without paid inference or modifications to the user's existing configurations.

## Acceptance boundary

Local deterministic engine parity, source feature preservation, protocol contract parity, and real third-party host inference qualification are different claims. The first two have strong differential evidence, and the eight provider contracts now have direct wire evidence. External authenticated services, remaining actual agent sessions, native-language review, Intel macOS and PyPI publication remain unverified. Hosted functionality is outside the copied public implementation. Do not represent this audit as universal semantic equivalence or certification of every external service.

## Follow-up

See [the follow-up release qualification](final-qualification.md) for 24 paired installation topologies, two fixed-context local-model comparisons, and the exact PyPI publication blocker.
