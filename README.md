# Syag

Shared codebase context for humans and AI agents.

Syag is an independent, early-development open-source project. The initial goal is feature parity, not new functionality. No PyPI release or hosted service is currently qualified.

## Install from source (pre-release)

Syag is not yet published to PyPI. Do not install or upgrade a package by
the bare registry name until its ownership and release are verified.

```bash
git clone https://github.com/TheHalfMoon/Syag.git
cd Syag
uv sync --locked --extra mcp
uv run --no-sync syag --help
```

Use the checkout's `uv run --no-sync syag` command to index code, query the
graph, and configure project-scoped agent integrations. The first planned
release is v0.1.0; the site and hosted service are deferred.
Native plugin manifests target the corresponding official Git release tag.
Until that tag exists, use the local checkout's project-scoped installation.

For MCP HTTP transport, loopback is the default. Any non-loopback bind
requires a nonblank API key; use a secure transport when connecting remotely.

## Local development

```bash
uv sync
uv run syag --help
```

The intended local engine, CLI, knowledge graph, agent integrations, MCP server, and tests are imported from the upstream snapshot and are being qualified under the Syag identity.

## Hosted platform

The hosted application, pricing website, and managed service are not yet implemented in this repository. No paid plan, signup, or hosted service is offered at this stage.

## Documentation and provenance

- [Architecture](ARCHITECTURE.md)
- [Source and modifications](SOURCE_PROVENANCE.md)
- [License](LICENSE), [original MIT terms](LICENSE-MIT), and [notices](NOTICE)
