# Syag — Szybki start

Syag przekształca lokalny kod źródłowy i dokumenty w przeszukiwalny graf wiedzy dla programistów i asystentów kodowania.

## Instalacja

Zainstaluj Git i uv. Pakiet nie został jeszcze opublikowany w PyPI; użyj oficjalnego źródła.

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@main"
syag --help
~~~

## Analiza lokalna

W katalogu projektu ustaw backend na none. Analiza kodu nie wymaga wtedy modelu ani płatnego API.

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

## Wyszukiwanie i integracja

Zastąp nazwy funkcji nazwami ze swojego projektu i wybierz tylko potrzebną integrację. Sprawdź wyniki.

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## Więcej informacji

Do dokumentów można skonfigurować lokalną usługę Ollama. Pełny przewodnik obejmuje MCP, eksport, aktualizacje i prywatność. Witryna i usługa hostowana nie są jeszcze dostępne w tym wydaniu.

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)
