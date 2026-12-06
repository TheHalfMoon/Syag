# Gemini CLI and Droid host contract qualification

The installed Syag v0.1.0 package was tested on Apple Silicon macOS. The actual Gemini CLI 0.38.1 and Droid 0.144.2 hosts each discovered the Syag query_graph tool, executed it over stdio, returned the correct directed call edge from the synthetic graph, and completed successfully. The provider responses were deterministic loopback fixtures, not model-generated responses. No paid inference provider was contacted.

The exact reproducer, scripts/verify_agent_host_contract.py, completed both tests with exit zero. Its SHA-256 at execution was 7e70758f553ae52c7aad88b56adc17172c60ed26161692492abce01a19f7e2f9.

## Gemini

- The isolated Gemini settings file uses an absolute command path and a JSON argument array. It restricts the MCP server to query_graph.
- A local synthetic Google-compatible endpoint returned a function call; the actual CLI executed the tool, returned the graph result to the endpoint and displayed a final message. The successful tool output contained the login-to-authentication call.
- A separate real Qwen2.5:3b local-model attempt, through an isolated protocol bridge, called the tool but chose an unrelated search question and received "No matching nodes found." This is evidence of the live transport, not a correct answer or qualification of Google's Gemini inference.

## Droid

The earlier registration command appeared successful but the actual persisted configuration split both paths on spaces. This was a host CLI argument-tokenization issue, not a missing Syag tool. An explicit JSON command string and argument array preserved both paths; the actual host then discovered the server and loaded query_graph using its native ToolSearch.

The default read-only session and the Medium autonomy session refused the tool under Droid's own approval rules. The isolated scripted contract test used High autonomy only in a disposable fixture with a synthetic provider that emitted exactly two allowed calls: ToolSearch for the single query_graph tool, then query_graph with the fixed synthetic question. The MCP configuration also allowed only query_graph. That test passed. No existing user configuration or permanent approval was changed; no blanket permission change is recommended.

For normal use, register the installed absolute executable and graph path in Droid's documented JSON format, restrict the allowed tools as appropriate, and approve the particular MCP operation through the host's normal approval flow. The following illustrates the syntax; replace both absolute paths with your own.

    {
      "mcpServers": {
        "syag": {
          "type": "stdio",
          "command": "/absolute/path/to/syag-mcp",
          "args": ["--graph", "/absolute/project/syag-out/graph.json"],
          "enabledTools": ["query_graph"]
        }
      }
    }

Official host documentation: https://docs.factory.com/harness/mcp.

The real Qwen2.5:3b session successfully discovered query_graph after fixing the paths, but the host denied execution at the read-only autonomy level. A separate restricted local-model bridge also failed to complete the tool selection. These attempts do not qualify autonomous Droid reasoning.

## Reproduce

Use an isolated synthetic graph with an authentication() node and a login() calls edge, a verified installed syag-mcp executable, and the actual Gemini CLI or Droid executable on PATH.

    python scripts/verify_agent_host_contract.py --syag-mcp /absolute/path/to/syag-mcp --graph /absolute/fixture/syag-out/graph.json --output /path/to/new/receipt-directory --host gemini

The additional explicit flag --allow-isolated-droid-contract is required when selecting --host droid or --host both. It is intentionally not a default user workflow. The local scripted provider is limited to the synthetic question and graph, and the test does not use a real model or require provider credentials.

## Qualification boundary

Gemini CLI and Droid now have real host tool-execution evidence against synthetic model responses. Existing local model-driven successful sessions remain OpenCode, Claude Code, Codex and Pi. This is not certification of all third-party sessions, actual Gemini inference, all remote services, semantic accuracy or universal Graphify equivalence.
