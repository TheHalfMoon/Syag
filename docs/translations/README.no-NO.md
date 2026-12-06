# Syag — Hurtigstart

Syag gjør lokal kildekode og dokumenter om til en søkbar kunnskapsgraf for utviklere og kodeassistenter.

## Installasjon

Installer Git og uv. Pakken er ikke publisert på PyPI ennå; bruk den offisielle kilden.

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@main"
syag --help
~~~

## Lokal analyse

Sett backend til none i prosjektmappen. Kodeanalyse krever da ingen modell eller betalt API.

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

## Søk og integrasjon

Bytt ut funksjonsnavnene med navn fra prosjektet, og velg bare nødvendig integrasjon. Kontroller resultatene.

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## Mer informasjon

Lokal Ollama kan konfigureres for dokumenter. Den fullstendige veiledningen dekker MCP, eksport, oppdateringer og personvern. Nettsted og driftet tjeneste er ikke inkludert ennå.

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)
