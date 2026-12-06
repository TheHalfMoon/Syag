# Syag — Rychlý start

Syag vytváří z místního zdrojového kódu a dokumentů prohledávatelný znalostní graf pro vývojáře a programovací asistenty.

## Instalace

Nainstalujte Git a uv. Balíček zatím není publikován na PyPI; použijte oficiální zdroj.

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@main"
syag --help
~~~

## Místní analýza

V adresáři projektu nastavte backend na none. Analýza kódu pak nevyžaduje model ani placené API.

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

## Vyhledávání a integrace

Nahraďte názvy funkcí skutečnými názvy v projektu a vyberte pouze potřebnou integraci. Ověřte výsledky před použitím.

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## Další informace

Pro dokumenty lze nakonfigurovat místní Ollama. Podrobný návod popisuje MCP, export, aktualizace a ochranu soukromí. Web a hostovaná služba zatím nejsou součástí vydání.

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)
