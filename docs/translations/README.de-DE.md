# Syag — Schnellstart

Syag verwandelt lokalen Quellcode und Dokumente in einen durchsuchbaren Wissensgraphen für Entwickler und Programmierassistenten.

## Installation

Installieren Sie Git und uv. Das Paket ist noch nicht auf PyPI veröffentlicht; verwenden Sie die offizielle Quelle.

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@main"
syag --help
~~~

## Lokale Analyse

Setzen Sie im Projektverzeichnis das Backend auf none. Die Codeanalyse benötigt dann weder ein Modell noch eine kostenpflichtige API.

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

## Suche und Integration

Ersetzen Sie die Funktionsnamen durch Namen aus Ihrem Projekt und wählen Sie nur die benötigte Integration. Prüfen Sie die Ergebnisse.

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## Weitere Informationen

Für Dokumente kann ein lokales Ollama eingerichtet werden. Die vollständige Anleitung behandelt MCP, Exporte, Aktualisierungen und Datenschutz. Website und gehosteter Dienst gehören noch nicht zu dieser Version.

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)
