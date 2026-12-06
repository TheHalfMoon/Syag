# Syag — Gyors kezdés

A Syag a helyi forráskódot és dokumentumokat kereshető tudásgráffá alakítja a fejlesztők és kódoló asszisztensek számára.

## Telepítés

Telepítse a Git és uv eszközöket. A csomag még nincs közzétéve a PyPI-n; használja a hivatalos forrást.

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@main"
syag --help
~~~

## Helyi elemzés

A projektmappában állítsa a backend értékét none-ra. A kódelemzéshez így nem szükséges modell vagy fizetős API.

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

## Keresés és integráció

Cserélje a függvényneveket a projektben szereplő nevekre, és csak a szükséges integrációt válassza. Ellenőrizze az eredményeket.

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## További információ

Dokumentumokhoz helyi Ollama állítható be. A teljes útmutató az MCP-t, exportálást, frissítést és adatvédelmet is ismerteti. A webhely és a hosztolt szolgáltatás még nincs benne.

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)
