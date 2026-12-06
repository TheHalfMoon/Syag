# Syag — Pornire rapidă

Syag transformă codul sursă și documentele locale într-un graf de cunoștințe interogabil pentru dezvoltatori și asistenți de programare.

## Instalare

Instalați Git și uv. Pachetul nu este încă publicat pe PyPI; utilizați sursa oficială.

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@main"
syag --help
~~~

## Analiză locală

În directorul proiectului, setați backend la none. Analiza codului nu necesită model sau API cu plată.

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

## Căutare și integrare

Înlocuiți numele funcțiilor cu cele din proiect și alegeți doar integrarea necesară. Verificați rezultatele.

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## Mai multe informații

Pentru documente se poate configura Ollama local. Ghidul complet descrie MCP, exporturile, actualizările și confidențialitatea. Site-ul și serviciul găzduit nu sunt încă incluse.

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)
