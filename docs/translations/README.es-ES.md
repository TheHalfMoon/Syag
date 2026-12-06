# Syag — Inicio rápido

Syag convierte código fuente y documentos locales en un grafo de conocimiento consultable para desarrolladores y asistentes de programación.

## Instalación

Instala Git y uv. El paquete aún no se ha publicado en PyPI; usa la fuente oficial.

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"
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

---

## Qué hace

Lo que obtienes de inmediato:

| Capacidad | Qué obtienes |
|---|---|
| **Componentes más conectados** | Los conceptos por los que fluye todo — los hubs del grafo (también llamados *god nodes*) |
| **Subsistemas** | El grafo dividido en grupos cohesivos (Leiden *comunidades*), cada uno con una etiqueta sin LLM |
| **Enlaces entre archivos** | `calls` / `imports` / `inherits` / `mixes_in` resueltos en ~40 lenguajes mediante AST de tree-sitter |
| **Query, path, explain** | Haz una pregunta, traza la ruta entre dos cosas o explica un concepto, todo contra `graph.json` |
| **Justificación + referencias de docs** | Los comentarios `# NOTE:` / `# WHY:` y las citas de ADR/RFC se convierten en nodos de primera clase enlazados al código |
| **Más allá del código** | Documentos, PDF, imágenes y vídeo/audio, todos se mapean en el mismo grafo |
| **Local primero** | El código se analiza localmente con tree-sitter (sin LLM, nada sale de tu máquina); solo la pasada semántica sobre documentos/medios llama a un backend, y solo si configuras uno |

---

## Cuándo recurrir a Syag

Recurre al grafo cuando necesitas entender una base de código, no solo leerla de principio a fin:

| Situación | Qué preguntarle a Syag |
|---|---|
| Incorporarte a un proyecto desconocido | «Explica cómo se conectan los componentes principales.» |
| Modificar un componente compartido | «Traza sus llamadores y dependencias.» |
| Investigar un bug | «Muestra la ruta entre este endpoint y el almacenamiento.» |
| Retomar trabajo anterior | «Encuentra las decisiones de diseño y notas relevantes.» |

---

## Requisitos previos

| Requisito | Mínimo | Comprobar | Instalar |
|---|---|---|---|
| Python | 3.11.5–3.14 | `python --version` | [python.org](https://www.python.org/downloads/) |
| uv *(recomendado)* | cualquiera | `uv --version` | `curl -LsSf https://astral.sh/uv/install.sh \| sh` |
| pipx *(alternativa)* | cualquiera | `pipx --version` | `pip install pipx` |

**Instalación rápida en macOS (Homebrew):**
```bash
brew install python@3.12 uv
```

**Instalación rápida en Windows:**
```powershell
winget install astral-sh.uv
```

**Ubuntu/Debian:**
```bash
sudo apt install python3.12 python3-pip pipx
# or install uv:
curl -LsSf https://astral.sh/uv/install.sh | sh
```

---

## Install

> Official source: [TheHalfMoon/Syag](https://github.com/TheHalfMoon/Syag). Use the tagged Git source or [verified release assets](https://github.com/TheHalfMoon/Syag/releases/tag/v0.1.0). PyPI is not published.

```bash
uv tool install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"   # recommended, isolated env (if 'syag' isn't found after, run: uv tool update-shell)
pipx install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"      # alternative
pip install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"       # may need PATH setup, see Troubleshooting below
```

Luego ejecuta `syag install` una vez. Detecta qué asistente usas y registra la skill, por lo que no hay configuración por asistente. Abre tu asistente de IA y escribe `/syag .`

Para instalar la skill del asistente en el repositorio actual en lugar de tu perfil
de usuario, añade `--project`:

```bash
syag install --project
syag install --project --platform codex
```

Las instalaciones acotadas al proyecto escriben bajo el directorio actual, por ejemplo
`.claude/skills/syag/SKILL.md` o `.agents/skills/syag/SKILL.md` (más un
sidecar `references/` que la skill carga bajo demanda), e
imprimen una pista de `git add` para los archivos que se pueden confirmar.
Los comandos por plataforma que admiten instalaciones acotadas al proyecto aceptan el mismo flag,
por ejemplo `syag claude install --project` o `syag codex install --project`.

> [!TIP]
> ¿Te topas con `command not found`, un problema de `pip` en Mac/Windows, comillas en PowerShell, uso de `uvx`, peculiaridades de PATH en git-hooks, o el modo estricto? Consulta **[Instalación](../USER_GUIDE.md)** y **[Resolución de problemas](../USER_GUIDE.md)**.

<details>
<summary><b>Elige tu plataforma</b> (más de 20 asistentes, haz clic para expandir)</summary>

| Plataforma | Comando de instalación |
|----------|----------------|
| Claude Code (Linux/Mac) | `syag install` |
| Claude Code (Windows) | `syag install` (auto-detectado) o `syag install --platform windows` |
| CodeBuddy | `syag install --platform codebuddy` |
| Codex | `syag install --platform codex` (invócalo con `$syag`) |
| OpenCode | `syag install --platform opencode` |
| Kilo Code | `syag install --platform kilo` |
| GitHub Copilot CLI | `syag install --platform copilot` |
| VS Code Copilot Chat | `syag vscode install` |
| Aider | `syag install --platform aider` |
| OpenClaw | `syag install --platform claw` |
| Factory Droid | `syag install --platform droid` |
| Trae | `syag install --platform trae` |
| Trae CN | `syag install --platform trae-cn` |
| Gemini CLI | `syag install --platform gemini` |
| Hermes | `syag install --platform hermes` |
| Kimi Code | `syag install --platform kimi` |
| Amp | `syag amp install` |
| Agent Skills (cross-framework) | `syag install --platform agents` (alias `--platform skills`) |
| Kiro IDE/CLI | `syag kiro install` |
| Pi coding agent | `syag install --platform pi`, más `syag pi guard install` para el guard nativo |
| Cursor | `syag cursor install` |
| Devin CLI | `syag devin install` |
| Google Antigravity | `syag antigravity install` |

Los usuarios de Codex también necesitan `multi_agent = true` bajo `[features]` en `~/.codex/config.toml` para la extracción paralela. CodeBuddy usa el mismo mecanismo de herramienta Agent y hook PreToolUse que Claude Code. Factory Droid usa la herramienta `Task` para el despacho paralelo de subagentes. OpenClaw y Aider usan extracción secuencial (el soporte de agentes en paralelo todavía es incipiente en esas plataformas). Trae usa la herramienta Agent para el despacho paralelo de subagentes y **no** admite hooks `PreToolUse`, por lo que AGENTS.md es el mecanismo siempre activo.

`--platform agents` (alias `--platform skills`) apunta a las ubicaciones genéricas entre frameworks de [Agent-Skills](https://github.com/anthropics/skills): el `~/.agents/skills/` global de usuario de la especificación (leído por `npx skills` y los frameworks que cumplen la especificación) para una instalación global, y `./.agents/skills/` para una instalación de proyecto (`--project`). El `syag install` simple se mantiene de una sola plataforma (Claude Code) por diseño: usa la plataforma nombrada `agents` cuando quieras que la skill sea descubrible por cualquier framework que lea `.agents/skills`.

Pi no tiene un hook `PreToolUse`, por lo que `syag pi guard install` registra una extensión nativa de Pi (vía el propio `pi install <package directory>` de Pi) que ejecuta el `syag hook-guard` instalado antes de las llamadas `read`, `grep`, `find` y de tipo búsqueda `bash` de Pi. Las decisiones sobre grafo fresco/obsoleto y la denegación de lectura indexada una vez por sesión de `SYAG_HOOK_STRICT=1` provienen de esa misma política, por lo que Pi iguala el comportamiento del hook de Claude Code; la orientación llega como un mensaje de dirección `<system-reminder source="syag">`. Necesita Pi 0.58.4 o posterior: las versiones anteriores dejan que un mensaje de dirección omita el resto de un lote de llamadas de herramientas en paralelo. El paquete viene dentro de la instalación de Syag, así que instala Syag de forma persistente (`uv tool install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` o `pipx install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"`, no `uvx`), reinicia Pi después de instalar o actualizar, y elimínalo con `syag pi guard uninstall`. Solo se inspeccionan los objetivos de archivo locales; el hook necesita `syag` en una entrada de `PATH` absoluta fuera del proyecto, está acotado a una llamada de dos segundos y 256 KiB de entrada/64 KiB de salida, y falla abriendo. El mismo paquete también se carga en [Oh My Pi](https://github.com/can1357/oh-my-pi): `omp plugin install "$(syag pi guard path)"`. La ruta registrada contiene la versión de Python y el venv, así que vuelve a ejecutar `syag pi guard install` después de cambiar cualquiera de los dos, y elimina la entrada antigua con `pi remove <old path>`.

> Codex usa `$syag` en lugar de `/syag`.

</details>

<details>
<summary><b>Extras opcionales</b> (instala solo lo que necesites)</summary>

| Extra | Qué añade | Instalar |
|---|---|---|
| `pdf` | Extracción de PDF | `uv tool install "syag[pdf] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `office` | Soporte de `.docx` y `.xlsx` | `uv tool install "syag[office] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `google` | Renderizado de Google Sheets | `uv tool install "syag[google] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `video` | Transcripción de vídeo/audio (faster-whisper + yt-dlp) | `uv tool install "syag[video] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `mcp` | Servidor MCP por stdio | `uv tool install "syag[mcp] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `neo4j` | Soporte de push a Neo4j | `uv tool install "syag[neo4j] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `falkordb` | Soporte de push a FalkorDB | `uv tool install "syag[falkordb] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `svg` | Exportación de grafo en SVG | `uv tool install "syag[svg] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `leiden` | Detección de comunidades Leiden (graspologic en Python < 3.13; backend nativo en 3.13+) | `uv tool install "syag[leiden] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `ollama` | Inferencia local con Ollama | `uv tool install "syag[ollama] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `openai` | APIs de OpenAI / compatibles con OpenAI | `uv tool install "syag[openai] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `gemini` | API de Google Gemini | `uv tool install "syag[gemini] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `anthropic` | API de Anthropic Claude (`--backend claude`, usa `ANTHROPIC_API_KEY`) | `uv tool install "syag[anthropic] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `bedrock` | AWS Bedrock (usa IAM, sin clave de API) | `uv tool install "syag[bedrock] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `azure` | Azure OpenAI Service (`--backend azure`, usa `AZURE_OPENAI_API_KEY` + `AZURE_OPENAI_ENDPOINT`) | `uv tool install "syag[openai] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `sql` | Extracción de esquema SQL | `uv tool install "syag[sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `postgres` | Introspección en vivo de PostgreSQL (`--postgres DSN`) | `uv tool install "syag[postgres] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `dm` | Extracción de AST de BYOND DreamMaker `.dm`/`.dme` (puede necesitar un compilador C + `python3-dev` si ningún wheel coincide con tu plataforma) | `uv tool install "syag[dm] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `terraform` | Extracción de AST de Terraform / HCL `.tf`/`.tfvars`/`.hcl` | `uv tool install "syag[terraform] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `pascal` | Extracción de AST de Pascal / Delphi `.pas`/`.dpr`/`.dpk`/`.inc` (aristas `calls`/`inherits` más precisas; recurre a un extractor por regex cuando está ausente) | `uv tool install "syag[pascal] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `ocaml` | Extracción de AST de OCaml `.ml`/`.mli` | `uv tool install "syag[ocaml] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `commonlisp` | Extracción de AST de Common Lisp `.lisp`/`.cl`/`.lsp`/`.asd` | `uv tool install "syag[commonlisp] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `robot` | Extracción de Robot Framework `.robot`/`.resource` (suites, casos de prueba, keywords, aristas de llamada a keyword e importación de recurso/librería) | `uv tool install "syag[robot] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `chinese` | Segmentación de consultas en chino (jieba) | `uv tool install "syag[chinese] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `all` | Todo lo anterior | `uv tool install "syag[all] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |

</details>

---

## Haz que tu asistente siempre use el grafo

Ejecuta esto una vez en tu proyecto después de construir un grafo:

Ejecuta `syag <platform> install` una vez en tu proyecto, por ejemplo `syag claude install` o `syag codex install` (o `syag install --platform <name>`).

Esto escribe un pequeño archivo de configuración que le indica a tu asistente que consulte el grafo de conocimiento para preguntas sobre el código, prefiriendo consultas acotadas como `syag query "<question>"` antes que leer el informe completo o hacer grep sobre los archivos en bruto.

- **Plataformas con hooks** (Claude Code, Gemini CLI): un hook se dispara automáticamente antes de las llamadas de herramientas de tipo búsqueda (y, en Claude Code, antes de leer archivos fuente uno a uno mediante las herramientas Read/Glob) y orienta a tu asistente hacia la ruta del grafo.
- **Plataformas con archivos de instrucciones** (Codex, OpenCode, Cursor, etc.): los archivos de instrucciones persistentes (`AGENTS.md`, `.cursor/rules/`, etc.) aportan la misma orientación de consulta-primero.

`GRAPH_REPORT.md` sigue disponible para una revisión amplia de la arquitectura.

Exactamente qué archivos escribe cada plataforma (el `CODEBUDDY.md` + hooks `PreToolUse` de CodeBuddy, el `AGENTS.md` de Codex, el plugin nativo `.kilo` de Kilo, la regla `alwaysApply` de Cursor, etc.) se cubre en **[Configuración siempre activa](../USER_GUIDE.md)**.

Para eliminar syag de todas las plataformas a la vez: `syag uninstall` (añade `--purge` para borrar también `syag-out/`). O usa el comando por plataforma (p. ej., `syag claude uninstall`).

### ¿Skills de CLI o instrucciones de MCP?

Las instrucciones instaladas por `syag install` y las que vienen con una conexión MCP de Syag describen formas distintas de consultar un grafo:

| Configuración | Orientación a usar | Acceso de consulta |
|---|---|---|
| CLI local y skill de asistente instalada | Las instrucciones de plataforma escritas por `syag install` | Ejecuta `syag query`, `syag path` y `syag explain` contra el grafo local (`syag-out/` por defecto). |
| Servidor MCP de Syag conectado | Las instrucciones de la conexión y las herramientas listadas por ese servidor | Llama a las herramientas MCP listadas contra el grafo servido por esa conexión. Los nombres y descripciones de las herramientas provienen del servidor. |

Ambas fomentan consultas acotadas al grafo antes que búsquedas amplias sobre la fuente. Elige las instrucciones que coincidan con las herramientas a las que tu asistente puede acceder realmente; ninguno de los bloques establece una regla de precedencia universal para los archivos de instrucciones de tu asistente. Si usas ambas integraciones, identifica qué grafo consulta cada una y elige una ruta de consulta principal en lugar de copiar dos bloques de instrucciones incondicionales en `AGENTS.md`.

`syag install` instala la integración local del asistente; no establece una conexión MCP. Un cliente MCP no necesita ejecutar consultas de CLI locales para usar su servidor conectado. Un servidor alojado localmente todavía necesita su propia instalación de Syag y su grafo, mientras que una conexión alojada puede servir un grafo que no está presente en el directorio de trabajo del cliente. Si faltan las herramientas esperadas, comprueba la instalación de CLI o la conexión MCP correspondiente en lugar de tratar las instrucciones de la otra configuración como intercambiables.

---

## Conecta tu asistente mediante MCP

Install the local MCP extra from the official source. Configure the client with the absolute path to the installed `syag-mcp` executable and `--graph /absolute/project/syag-out/graph.json`. No hosted account is required. For OpenCode 2.x, see the [release notes](https://github.com/TheHalfMoon/Syag/releases/tag/v0.1.0) and the local guide.

| Herramienta | Qué hace |
|---|---|
| `query_graph` | Haz una pregunta en lenguaje natural y recibe el subgrafo relevante |
| `shortest_path` | Rastrea cómo se conectan dos nodos |
| `get_node` / `get_neighbors` | Busca un nodo y con qué está en contacto |
| `get_community` / `god_nodes` | Comunidades detectadas y los hubs más conectados |
| `get_section` | Lee una región etiquetada del grafo |
| `graph_stats` | Tamaño, lenguajes y desglose de aristas del grafo |

El servidor también expone herramientas de PR (`list_prs`, `get_pr_impact`, `triage_prs`) para que tu asistente pueda revisar pull requests con contexto del grafo.

---

## Qué hay en el informe

`GRAPH_REPORT.md` resume los componentes más conectados, los subsistemas y las rutas clave para una revisión amplia de la arquitectura. Cómo se construye el grafo y qué contiene: **[Cómo funciona syag](../USER_GUIDE.md)**.

---

## Qué archivos maneja: ~40 languages

syag analiza ~40 lenguajes de programación localmente con AST de tree-sitter, y mapea documentos, PDF, imágenes y audio/vídeo mediante una pasada semántica opcional. Lista completa: **[Entradas compatibles](../USER_GUIDE.md)**.

---

## Comandos comunes

```bash
/syag .                        # build graph for current folder
/syag ./docs --update          # re-extract only changed files
/syag . --cluster-only         # rerun clustering without re-extracting
/syag . --cluster-only --resolution 1.5      # more granular subsystems
/syag . --cluster-only --exclude-hubs 99     # suppress utility super-hubs from most-connected-component rankings
/syag . --no-viz               # skip the HTML, just the report + JSON
/syag . --wiki                 # build a markdown wiki from the graph
syag export callflow-html      # Mermaid architecture/call-flow HTML (auto-regenerates on every git commit if hook is installed)

/syag query "what connects auth to the database?"
/syag path "UserService" "DatabasePool"
/syag explain "RateLimiter"

/syag add https://arxiv.org/abs/1706.03762   # fetch a paper and add it
/syag add <youtube-url>                       # transcribe and add a video

syag hook install              # auto-rebuild on commit + branch checkout (run `syag update .` after `git pull`: see "Recommended workflow" below)
syag merge-graphs a.json b.json              # combine two graphs

syag prs                       # PR dashboard: CI state, review status, worktree mapping
syag prs 42                    # deep dive on PR #42 with graph impact
syag prs --triage              # AI ranks your review queue (uses whatever backend is configured)
syag prs --conflicts           # PRs sharing graph subsystems: merge-order risk
```

Consulta la [referencia completa de comandos](#full-command-reference) más abajo.

---

## Ignorar archivos

syag respeta `.gitignore` y admite patrones `--exclude` y un `.syagignore` del proyecto. Detalles: **[Configuración](../USER_GUIDE.md)**.

## Configuración del proyecto

Crea un `.syagrc` en la raíz del escaneo para ajustes que pertenecen al proyecto en lugar de a una sola ejecución. Un `key=value` por línea; las líneas que empiezan con `#` son comentarios.

**Extensiones ambiguas.** Algunas extensiones significan lenguajes distintos en proyectos distintos: `.inc` es PHP en pfSense, Pascal en un árbol de Delphi, SQL o ensamblador en otros sitios; `.h` es C o C++; `.m` es Objective-C o MATLAB. syag tiene que elegir un único valor por defecto global, y cuando elige mal el archivo no falla: se analiza como el lenguaje equivocado y produce un puñado de nodos incidentales, así que el grafo parece poblado mientras los símbolos reales faltan. Declara lo que significa la extensión en tu repositorio:

```
# .syagrc
# A language name:
language.inc=php
# Or an extension syag already knows:
language.tpl=.ts
# Baked into the git hooks (see Team setup):
viz_node_limit=0
```

La declaración fluye a través de la clasificación, la selección de extractor, la gramática y la resolución, las importaciones, `syag watch` y la caché de AST (un archivo re-analizado bajo un lenguaje distinto nunca reutiliza la entrada antigua), y el mismo `.syagrc` es leído por `extract`, `update`, los hooks, el servidor MCP y la skill `/syag`. Un error de tipeo se reporta una vez en stderr y el escaneo continúa con los valores por defecto. Cómo interactúan las declaraciones con el almacenamiento en caché, las reconstrucciones incrementales y la resolución de importaciones: **[Configuración](../USER_GUIDE.md)**.

---

## Configuración de equipo

Confirma o comparte el grafo para que todo tu equipo consulte el mismo contexto, y revisa las pull requests con contexto del grafo. Consulta **[Comparte contexto con tu equipo](../USER_GUIDE.md)** y **[Revisa pull requests](../USER_GUIDE.md)**.

---

## Usar el grafo directamente

Más allá de tu asistente de IA, consulta `graph.json` directamente desde la CLI con `syag query`, `syag path` y `syag explain`. Un nombre que coincide con varios nodos se rechaza con los candidatos listados en lugar de adivinarse. Los scripts pueden leer el resultado desde el código de salida: `0` una respuesta, `3` un nombre ambiguo, `4` ningún nodo coincidente. Consulta **[Haz mejores preguntas al grafo](../USER_GUIDE.md)** y la **[referencia de consultas](../USER_GUIDE.md)**.

---

## Variables de entorno

Los backends, las claves de API, el comportamiento de los hooks y el ajuste se controlan con variables de entorno. Tabla completa: **[Configuración](../USER_GUIDE.md)**.

---

## Privacidad

- **Archivos de código**: procesados localmente vía tree-sitter. Nada sale de tu máquina. Un corpus solo de código no requiere clave de API: `syag extract` se ejecuta totalmente sin conexión. En un repositorio mixto, añade `--code-only` para indexar solo el código y omitir los documentos/PDF/imágenes que de otro modo necesitarían un LLM.
- **Vídeo / audio**: transcritos localmente con faster-whisper. Nada sale de tu máquina.
- **Documentos, PDF, imágenes**: enviados a tu asistente de IA para extracción semántica (vía la skill `/syag`, usando el modelo que ejecute tu sesión de IDE). El `syag extract` sin interfaz requiere `GEMINI_API_KEY` / `GOOGLE_API_KEY` (Gemini), `MOONSHOT_API_KEY` (Kimi), `ANTHROPIC_API_KEY` (Claude), `OPENAI_API_KEY` (OpenAI), `DEEPSEEK_API_KEY` (DeepSeek), una instancia de Ollama en ejecución (`OLLAMA_BASE_URL`), credenciales de AWS vía la cadena de proveedores estándar (Bedrock - sin clave de API necesaria, usa IAM), o el binario de la CLI `claude` (Claude Code - sin clave de API necesaria, usa tu suscripción de Claude). El flag `--dedup-llm` usa la misma clave.
- **Residencia de datos**: `syag extract` detecta automáticamente qué proveedor usar según qué clave de API esté configurada (prioridad: Gemini → Kimi → Claude → OpenAI → DeepSeek → Azure → Bedrock → Ollama). Para código con requisitos de residencia de datos, usa `--backend ollama` (totalmente local) o pasa un flag `--backend` explícito. Kimi (`MOONSHOT_API_KEY`) enruta a los servidores de Moonshot AI en China.
- **Sin telemetría**, sin seguimiento de uso, sin analíticas.
- **Registro de consultas**: cada llamada a `syag query`, `syag path`, `syag explain` y MCP `query_graph` se registra en `~/.cache/syag-queries.log` en formato JSON Lines (marca de tiempo, pregunta, corpus, nodos devueltos, duración). Las respuestas de subgrafo completas **no** se almacenan por defecto. Establece `SYAG_QUERY_LOG_DISABLE=1` para optar por no participar, o `SYAG_QUERY_LOG=/dev/null` para silenciar sin desactivar la ruta de código.

---

## Resolución de problemas

Problemas comunes de instalación y extracción y sus soluciones: **[Resolución de problemas](../USER_GUIDE.md)**.

---

## Referencia completa de comandos

Cada comando y flag, con ejemplos: **[Referencia de CLI](../USER_GUIDE.md)**.

---

## Reference additions

See [the full technical reference](../REFERENCE.md) for additional labeling limits, query configuration, the latest CLI options and examples. Hosted features are outside the local release. The original translated technical material is adapted from the licensed donor; native-language review is pending. The bare install command defaults to Claude Code; select your platform explicitly. Set SYAG_BACKEND=none for deterministic code-only use, because a backend can be auto-detected. Prefer the local guide for the current tested workflow.
