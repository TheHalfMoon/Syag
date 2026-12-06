# Syag — Inicio rápido

Syag convierte código fuente y documentos locales en un grafo de conocimiento consultable para desarrolladores y asistentes de programación.

## Instalación

Instala Git y uv. El paquete aún no se ha publicado en PyPI; usa la fuente oficial.

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@main"
syag --help
~~~

## Análisis local

En la carpeta del proyecto, establece el backend en none. El análisis de código no requiere un modelo ni una API de pago.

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

## Búsqueda e integración

Sustituye los nombres de funciones por los de tu proyecto y elige solo la integración necesaria. Verifica los resultados.

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## Más información

Para documentos puedes configurar Ollama local. La guía completa cubre MCP, exportaciones, actualizaciones y privacidad. El sitio web y el servicio alojado aún están fuera de esta versión.

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)
