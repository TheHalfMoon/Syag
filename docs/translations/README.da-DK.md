# Syag — Kom hurtigt i gang

Syag omdanner lokal kildekode og dokumenter til en søgbar vidensgraf for udviklere og kodeassistenter.

## Installation

Installer Git og uv. Pakken er endnu ikke udgivet på PyPI; brug den officielle kilde.

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@main"
syag --help
~~~

## Lokal analyse

Indstil backend til none i projektmappen. Kodeanalyse kræver derefter ingen model eller betalt API.

Bash / Zsh:

~~~sh
export SYAG_BACKEND=none
syag extract . --code-only --max-workers 1
syag cluster-only . --no-label
~~~

Windows PowerShell:

~~~powershell
$env:SYAG_BACKEND = 'none'
syag extract . --code-only --max-workers 1
syag cluster-only . --no-label
~~~

syag-out/graph.html

~~~sh
syag tree
syag export callflow-html
~~~

## Søgning og integration

Erstat funktionsnavnene med navne fra dit projekt, og vælg kun den relevante integration. Kontrollér resultaterne.

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## Mere information

Lokal Ollama kan konfigureres til dokumenter. Den fulde vejledning dækker MCP, eksport, opdateringer og privatliv. Websted og hostet tjeneste er ikke med i denne udgave.

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)
