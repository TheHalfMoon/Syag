# Syag — Snabbstart

Syag omvandlar lokal källkod och dokument till en sökbar kunskapsgraf för utvecklare och kodassistenter.

## Installation

Installera Git och uv. Paketet är ännu inte publicerat på PyPI; använd den officiella källan.

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@main"
syag --help
~~~

## Lokal analys

Ställ in backend på none i projektmappen. Kodanalysen kräver då varken modell eller betalt API.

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

## Sökning och integration

Ersätt funktionsnamnen med namn från ditt projekt och välj endast den integration du behöver. Kontrollera resultaten.

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## Mer information

För dokument kan lokal Ollama konfigureras. Den fullständiga guiden täcker MCP, export, uppdateringar och integritet. Webbplats och värdtjänst ingår ännu inte.

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)
