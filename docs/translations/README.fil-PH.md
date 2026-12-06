# Syag — Mabilis na pagsisimula

Ginagawang nahahanap na knowledge graph ng Syag ang lokal na source code at mga dokumento para sa mga developer at coding assistant.

## Pag-install

I-install ang Git at uv. Hindi pa nailalathala ang package sa PyPI; gamitin ang opisyal na source.

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@main"
syag --help
~~~

## Lokal na pagsusuri

Sa folder ng proyekto, itakda ang backend sa none. Hindi kailangan ng modelo o bayad na API para sa pagsusuri ng code.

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

## Paghahanap at integrasyon

Palitan ang mga pangalan ng function ayon sa proyekto at piliin lamang ang kinakailangang integrasyon. Suriin ang mga resulta.

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## Karagdagang impormasyon

Maaaring i-configure ang lokal na Ollama para sa mga dokumento. Saklaw ng buong gabay ang MCP, export, update at privacy. Hindi pa kasama ang website at hosted service.

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)
