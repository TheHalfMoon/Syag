# Syag — Início rápido

O Syag transforma código-fonte e documentos locais em um grafo de conhecimento consultável para desenvolvedores e assistentes de programação.

## Instalação

Instale Git e uv. O pacote ainda não foi publicado no PyPI; use a fonte oficial.

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@main"
syag --help
~~~

## Análise local

Na pasta do projeto, defina o backend como none. A análise de código não exige modelo nem API paga.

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

## Busca e integração

Substitua os nomes das funções pelos do seu projeto e escolha apenas a integração necessária. Verifique os resultados.

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## Mais informações

Você pode configurar o Ollama local para documentos. O guia completo aborda MCP, exportação, atualizações e privacidade. O site e o serviço hospedado ainda não estão incluídos.

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)
