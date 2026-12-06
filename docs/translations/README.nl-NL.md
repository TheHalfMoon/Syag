# Syag — Snel aan de slag

Syag zet lokale broncode en documenten om in een doorzoekbare kennisgraaf voor ontwikkelaars en programmeerassistenten.

## Installatie

Installeer Git en uv. Het pakket is nog niet op PyPI gepubliceerd; gebruik de officiële bron.

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@main"
syag --help
~~~

## Lokale analyse

Stel in de projectmap de backend in op none. Codeanalyse vereist dan geen model of betaalde API.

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

## Zoeken en integratie

Vervang functienamen door die uit je project en kies alleen de benodigde integratie. Controleer de resultaten.

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## Meer informatie

Voor documenten kun je lokale Ollama configureren. De volledige handleiding behandelt MCP, exports, updates en privacy. Website en gehoste dienst zijn nog niet inbegrepen.

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)
