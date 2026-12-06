# Syag — Быстрый старт

Syag превращает локальный исходный код и документы в граф знаний с поиском для разработчиков и помощников по программированию.

## Установка

Установите Git и uv. Пакет ещё не опубликован в PyPI; используйте официальный источник.

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"
syag --help
~~~

## Локальный анализ

В каталоге проекта установите backend в none. Для анализа кода не нужны модель или платный API.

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

## Поиск и интеграция

Замените имена функций именами из вашего проекта и выберите только нужную интеграцию. Проверяйте результаты.

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## Подробнее

Для документов можно настроить локальный Ollama. Полное руководство описывает MCP, экспорт, обновления и конфиденциальность. Сайт и размещённый сервис пока не входят в выпуск.

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)

---

## Что он делает

Что вы получаете «из коробки»:

| Возможность | Что вы получаете |
|---|---|
| **Наиболее связанные компоненты** | Концепции, через которые проходит всё — хабы графа (также называются *god nodes*) |
| **Подсистемы** | Граф, разбитый на связные группы (Leiden *communities*), каждая с меткой без участия LLM |
| **Межфайловые связи** | `calls` / `imports` / `inherits` / `mixes_in`, разрешённые для ~40 языков через AST tree-sitter |
| **Query, path, explain** | Задайте вопрос, проследите путь между двумя сущностями или объясните одну концепцию: всё на основе `graph.json` |
| **Обоснование + ссылки на документацию** | Комментарии `# NOTE:` / `# WHY:` и цитаты ADR/RFC становятся полноценными узлами, связанными с кодом |
| **За пределами кода** | Документация, PDF, изображения и видео/аудио: всё отображается в один и тот же граф |
| **Локально в первую очередь** | Код разбирается локально с помощью tree-sitter (без LLM, ничего не покидает вашу машину); только семантический проход по документации/медиа обращается к бэкенду, и только если вы его настроите |

---

## Когда обращаться к Syag

Обращайтесь к графу, когда нужно понять кодовую базу, а не просто прочитать её:

| Ситуация | Что спросить у Syag |
|---|---|
| Подключение к незнакомому проекту | «Объясните, как связаны основные компоненты.» |
| Изменение общего компонента | «Проследите его вызывающие стороны и зависимости.» |
| Расследование бага | «Покажите путь между этим эндпоинтом и хранилищем.» |
| Возвращение к прошлой работе | «Найдите соответствующие проектные решения и заметки.» |

---

## Предварительные требования

| Требование | Минимум | Проверка | Установка |
|---|---|---|---|
| Python | 3.11.5–3.14 | `python --version` | [python.org](https://www.python.org/downloads/) |
| uv *(рекомендуется)* | любой | `uv --version` | `curl -LsSf https://astral.sh/uv/install.sh \| sh` |
| pipx *(альтернатива)* | любой | `pipx --version` | `pip install pipx` |

**Быстрая установка на macOS (Homebrew):**
```bash
brew install python@3.12 uv
```

**Быстрая установка на Windows:**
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

Затем запустите `syag install` один раз. Он определяет, какого ассистента вы используете, и регистрирует навык, поэтому настройки под каждого ассистента не требуется. Откройте вашего ИИ-ассистента и введите `/syag .`

Чтобы установить навык ассистента в текущий репозиторий, а не в ваш пользовательский
профиль, добавьте `--project`:

```bash
syag install --project
syag install --project --platform codex
```

Установки на уровне проекта записываются в текущую директорию, например
`.claude/skills/syag/SKILL.md` или `.agents/skills/syag/SKILL.md` (плюс вспомогательный
каталог `references/`, который навык загружает по запросу), и
выводят подсказку `git add` для файлов, которые можно закоммитить.
Команды для конкретных платформ, поддерживающие установку на уровне проекта, принимают тот же флаг,
например `syag claude install --project` или `syag codex install --project`.

> [!TIP]
> Столкнулись с `command not found`, проблемой `pip` на Mac/Windows, экранированием в PowerShell, использованием `uvx`, странностями PATH в git-хуках или строгим режимом? Смотрите **[Installation](../USER_GUIDE.md)** и **[Troubleshooting](../USER_GUIDE.md)**.

<details>
<summary><b>Pick your platform</b> (20+ assistants, click to expand)</summary>

| Платформа | Команда установки |
|----------|----------------|
| Claude Code (Linux/Mac) | `syag install` |
| Claude Code (Windows) | `syag install` (определяется автоматически) или `syag install --platform windows` |
| CodeBuddy | `syag install --platform codebuddy` |
| Codex | `syag install --platform codex` (вызывается через `$syag`) |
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
| Agent Skills (кросс-фреймворк) | `syag install --platform agents` (алиас `--platform skills`) |
| Kiro IDE/CLI | `syag kiro install` |
| Pi coding agent | `syag install --platform pi`, плюс `syag pi guard install` для нативного стража |
| Cursor | `syag cursor install` |
| Devin CLI | `syag devin install` |
| Google Antigravity | `syag antigravity install` |

Пользователям Codex также нужно указать `multi_agent = true` в разделе `[features]` в `~/.codex/config.toml` для параллельного извлечения. CodeBuddy использует тот же механизм инструмента Agent и хука PreToolUse, что и Claude Code. Factory Droid использует инструмент `Task` для параллельной отправки субагентов. OpenClaw и Aider используют последовательное извлечение (поддержка параллельных агентов на этих платформах пока на ранней стадии). Trae использует инструмент Agent для параллельной отправки субагентов и **не** поддерживает хуки `PreToolUse`, поэтому AGENTS.md является постоянно работающим механизмом.

`--platform agents` (алиас `--platform skills`) нацелен на общие кросс-фреймворковые расположения [Agent-Skills](https://github.com/anthropics/skills): пользовательско-глобальное `~/.agents/skills/` из спецификации (читается `npx skills` и фреймворками, совместимыми со спецификацией) для глобальной установки и `./.agents/skills/` для установки на уровне проекта (`--project`). Простая команда `syag install` по задумке остаётся одноплатформенной (Claude Code): используйте именованную платформу `agents`, когда хотите, чтобы навык был обнаружим любым фреймворком, читающим `.agents/skills`.

У Pi нет хука `PreToolUse`, поэтому `syag pi guard install` регистрирует нативное расширение Pi (через собственную команду Pi `pi install <package directory>`), которое запускает установленный `syag hook-guard` перед вызовами `read`, `grep`, `find` и поисковыми вызовами `bash` в Pi. Решения о свежести/устаревании графа и отказ в индексированном чтении раз за сессию при `SYAG_HOOK_STRICT=1` исходят из той же политики, поэтому Pi повторяет поведение хуков Claude Code; руководство приходит как управляющее сообщение `<system-reminder source="syag">`. Требуется Pi 0.58.4 или новее: более ранние версии позволяли управляющему сообщению пропустить остаток пакета параллельных вызовов инструментов. Пакет поставляется внутри установки Syag, поэтому устанавливайте Syag постоянно (`uv tool install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` или `pipx install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"`, не `uvx`), перезапускайте Pi после установки или обновления и удаляйте его командой `syag pi guard uninstall`. Инспектируются только локальные файловые цели; хуку нужен `syag` в абсолютной записи `PATH` вне проекта, он ограничен вызовом в две секунды, 256 КиБ на входе / 64 КиБ на выходе, и отказывает «открыто» (fail open). Тот же пакет также загружается в [Oh My Pi](https://github.com/can1357/oh-my-pi): `omp plugin install "$(syag pi guard path)"`. Зарегистрированный путь содержит версию Python и venv, поэтому повторно запускайте `syag pi guard install` после изменения любого из них и удаляйте старую запись командой `pi remove <old path>`.

> Codex использует `$syag` вместо `/syag`.

</details>

<details>
<summary><b>Optional extras</b> (install only what you need)</summary>

| Extra | Что добавляет | Установка |
|---|---|---|
| `pdf` | Извлечение из PDF | `uv tool install "syag[pdf] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `office` | Поддержка `.docx` и `.xlsx` | `uv tool install "syag[office] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `google` | Отрисовка Google Sheets | `uv tool install "syag[google] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `video` | Транскрибация видео/аудио (faster-whisper + yt-dlp) | `uv tool install "syag[video] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `mcp` | Сервер MCP stdio | `uv tool install "syag[mcp] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `neo4j` | Поддержка выгрузки в Neo4j | `uv tool install "syag[neo4j] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `falkordb` | Поддержка выгрузки в FalkorDB | `uv tool install "syag[falkordb] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `svg` | Экспорт графа в SVG | `uv tool install "syag[svg] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `leiden` | Обнаружение сообществ методом Leiden (graspologic на Python < 3.13; нативный бэкенд на 3.13+) | `uv tool install "syag[leiden] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `ollama` | Локальный инференс Ollama | `uv tool install "syag[ollama] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `openai` | API OpenAI / OpenAI-совместимые | `uv tool install "syag[openai] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `gemini` | API Google Gemini | `uv tool install "syag[gemini] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `anthropic` | API Anthropic Claude (`--backend claude`, использует `ANTHROPIC_API_KEY`) | `uv tool install "syag[anthropic] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `bedrock` | AWS Bedrock (использует IAM, без API-ключа) | `uv tool install "syag[bedrock] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `azure` | Azure OpenAI Service (`--backend azure`, использует `AZURE_OPENAI_API_KEY` + `AZURE_OPENAI_ENDPOINT`) | `uv tool install "syag[openai] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `sql` | Извлечение SQL-схемы | `uv tool install "syag[sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `postgres` | Живая интроспекция PostgreSQL (`--postgres DSN`) | `uv tool install "syag[postgres] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `dm` | Извлечение AST BYOND DreamMaker `.dm`/`.dme` (может потребоваться C-компилятор + `python3-dev`, если под вашу платформу нет готового wheel) | `uv tool install "syag[dm] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `terraform` | Извлечение AST Terraform / HCL `.tf`/`.tfvars`/`.hcl` | `uv tool install "syag[terraform] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `pascal` | Извлечение AST Pascal / Delphi `.pas`/`.dpr`/`.dpk`/`.inc` (более точные рёбра `calls`/`inherits`; при отсутствии откатывается к regex-экстрактору) | `uv tool install "syag[pascal] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `ocaml` | Извлечение AST OCaml `.ml`/`.mli` | `uv tool install "syag[ocaml] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `commonlisp` | Извлечение AST Common Lisp `.lisp`/`.cl`/`.lsp`/`.asd` | `uv tool install "syag[commonlisp] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `robot` | Извлечение Robot Framework `.robot`/`.resource` (наборы, тест-кейсы, ключевые слова, рёбра вызовов ключевых слов и импортов ресурсов/библиотек) | `uv tool install "syag[robot] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `chinese` | Сегментация китайских запросов (jieba) | `uv tool install "syag[chinese] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `all` | Всё вышеперечисленное | `uv tool install "syag[all] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |

</details>

---

## Заставьте ассистента всегда использовать граф

Запустите это один раз в вашем проекте после построения графа:

Запустите `syag <platform> install` один раз в вашем проекте, например `syag claude install` или `syag codex install` (либо `syag install --platform <name>`).

Это записывает небольшой конфигурационный файл, который говорит вашему ассистенту обращаться к графу знаний при вопросах о кодовой базе, предпочитая ограниченные запросы вроде `syag query "<question>"` чтению полного отчёта или grep-поиску по сырым файлам.

- **Платформы с хуками** (Claude Code, Gemini CLI): хук срабатывает автоматически перед вызовами инструментов поискового типа (а в Claude Code: ещё и перед чтением исходных файлов по одному через инструменты Read/Glob) и подталкивает вашего ассистента к пути через граф.
- **Платформы с файлами инструкций** (Codex, OpenCode, Cursor и др.): постоянные файлы инструкций (`AGENTS.md`, `.cursor/rules/` и т. д.) дают то же самое руководство «сначала запрос».

`GRAPH_REPORT.md` по-прежнему доступен для широкого обзора архитектуры.

Какие именно файлы записывает каждая платформа (`CODEBUDDY.md` + хуки `PreToolUse` у CodeBuddy, `AGENTS.md` у Codex, нативный плагин `.kilo` у Kilo, правило `alwaysApply` у Cursor и так далее) описано в **[Настройка постоянной работы](../USER_GUIDE.md)**.

Чтобы удалить syag со всех платформ сразу: `syag uninstall` (добавьте `--purge`, чтобы также удалить `syag-out/`). Либо используйте команду для конкретной платформы (например, `syag claude uninstall`).

### CLI skills or MCP instructions?

Инструкции, устанавливаемые `syag install`, и те, что поставляются с MCP-подключением Syag, описывают разные способы запрашивать граф:

| Настройка | Какое руководство использовать | Доступ к запросам |
|---|---|---|
| Локальный CLI и установленный навык ассистента | Инструкции платформы, записанные `syag install` | Запускайте `syag query`, `syag path` и `syag explain` по локальному графу (`syag-out/` по умолчанию). |
| Подключённый MCP-сервер Syag | Инструкции подключения и инструменты, перечисленные этим сервером | Вызывайте перечисленные MCP-инструменты по графу, обслуживаемому этим подключением. Имена и описания инструментов приходят от сервера. |

Оба подхода поощряют ограниченные запросы к графу перед широким поиском по исходникам. Выбирайте те инструкции, которые соответствуют инструментам, к которым ваш ассистент действительно имеет доступ; ни один из этих блоков не устанавливает универсального правила приоритета для файлов инструкций вашего ассистента. Если вы используете обе интеграции, определите, какой граф запрашивает каждая, и выберите основной путь запросов вместо копирования двух безусловных блоков инструкций в `AGENTS.md`.

`syag install` устанавливает локальную интеграцию с ассистентом; он не устанавливает MCP-подключение. MCP-клиенту не нужно запускать локальные CLI-запросы, чтобы использовать свой подключённый сервер. Локально размещённому серверу по-прежнему нужны собственная установка Syag и граф, тогда как размещённое подключение может обслуживать граф, которого нет в рабочей директории клиента. Если ожидаемые инструменты отсутствуют, проверьте соответствующую установку CLI или MCP-подключение, а не считайте инструкции другой настройки взаимозаменяемыми.

---

## Подключите агента через MCP

Install the local MCP extra from the official source. Configure the client with the absolute path to the installed `syag-mcp` executable and `--graph /absolute/project/syag-out/graph.json`. No hosted account is required. For OpenCode 2.x, see the [release notes](https://github.com/TheHalfMoon/Syag/releases/tag/v0.1.0) and the local guide.

| Инструмент | Что он делает |
|---|---|
| `query_graph` | Задайте вопрос на естественном языке и получите релевантный подграф |
| `shortest_path` | Проследите, как связаны два узла |
| `get_node` / `get_neighbors` | Найдите узел и то, с чем он связан |
| `get_community` / `god_nodes` | Обнаруженные кластеры и наиболее связанные хабы |
| `get_section` | Прочитайте помеченную область графа |
| `graph_stats` | Размер, языки и разбивка рёбер графа |

Сервер также предоставляет инструменты для PR (`list_prs`, `get_pr_impact`, `triage_prs`), чтобы ваш агент мог проверять пул-реквесты с контекстом графа.

---

## Что содержится в отчёте

`GRAPH_REPORT.md` обобщает наиболее связанные компоненты, подсистемы и ключевые пути для широкого обзора архитектуры. Как строится граф и что он содержит: **[Как работает syag](../USER_GUIDE.md)**.

---

## Какие файлы он обрабатывает: ~40 языков

syag разбирает ~40 языков программирования локально с помощью AST tree-sitter и отображает документацию, PDF, изображения и аудио/видео через необязательный семантический проход. Полный список: **[Поддерживаемые входные данные](../USER_GUIDE.md)**.

---

## Распространённые команды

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

Смотрите [полный справочник команд](#full-command-reference) ниже.

---

## Игнорирование файлов

syag учитывает `.gitignore` и поддерживает шаблоны `--exclude` и проектный файл `.syagignore`. Подробности: **[Конфигурация](../USER_GUIDE.md)**.

## Конфигурация проекта

Создайте `.syagrc` в корне сканирования для настроек, которые относятся к проекту, а не к одному запуску. По одному `key=value` на строку; строки, начинающиеся с `#`, являются комментариями.

**Неоднозначные расширения.** Некоторые расширения означают разные языки в разных проектах: `.inc` это PHP на pfSense, Pascal в дереве Delphi, SQL или ассемблер в других местах; `.h` это C или C++; `.m` это Objective-C или MATLAB. syag вынужден выбрать один глобальный вариант по умолчанию, и когда он выбирает неверно, файл не падает с ошибкой: он разбирается как не тот язык и даёт горстку случайных узлов, поэтому граф выглядит заполненным, в то время как реальные символы отсутствуют. Объявите, что означает расширение в вашем репозитории:

```
# .syagrc
# A language name:
language.inc=php
# Or an extension syag already knows:
language.tpl=.ts
# Baked into the git hooks (see Team setup):
viz_node_limit=0
```

Объявление проходит через классификацию, выбор экстрактора, грамматику и разрешение, импорты, `syag watch` и кэш AST (файл, повторно разобранный под другим языком, никогда не переиспользует старую запись), и тот же `.syagrc` читается `extract`, `update`, хуками, MCP-сервером и навыком `/syag`. Опечатка один раз сообщается в stderr, и сканирование продолжается с настройками по умолчанию. Как объявления взаимодействуют с кэшированием, инкрементальными пересборками и разрешением импортов: **[Конфигурация](../USER_GUIDE.md)**.

---

## Настройка для команды

Закоммитьте или поделитесь графом, чтобы вся ваша команда запрашивала один и тот же контекст, и проверяйте пул-реквесты с контекстом графа. Смотрите **[Поделитесь контекстом с командой](../USER_GUIDE.md)** и **[Проверка пул-реквестов](../USER_GUIDE.md)**.

---

## Использование графа напрямую

Помимо вашего ИИ-ассистента, запрашивайте `graph.json` прямо из CLI с помощью `syag query`, `syag path` и `syag explain`. Имя, совпадающее с несколькими узлами, отклоняется с перечислением кандидатов, а не угадывается. Скрипты могут считать результат из кода выхода: `0` ответ, `3` неоднозначное имя, `4` нет подходящего узла. Смотрите **[Как задавать графу более качественные вопросы](../USER_GUIDE.md)** и **[справочник по запросам](../USER_GUIDE.md)**.

---

## Переменные окружения

Бэкенды, API-ключи, поведение хуков и тонкая настройка управляются переменными окружения. Полная таблица: **[Конфигурация](../USER_GUIDE.md)**.

---

## Конфиденциальность

- **Файлы кода**: обрабатываются локально через tree-sitter. Ничего не покидает вашу машину. Корпус, состоящий только из кода, не требует API-ключа: `syag extract` работает полностью офлайн. На смешанном репозитории добавьте `--code-only`, чтобы проиндексировать только код и пропустить документацию/PDF/изображения, которым иначе потребовался бы LLM.
- **Видео / аудио**: транскрибируется локально с помощью faster-whisper. Ничего не покидает вашу машину.
- **Документация, PDF, изображения**: отправляются вашему ИИ-ассистенту для семантического извлечения (через навык `/syag`, используя ту модель, на которой работает ваша сессия IDE). Безголовый `syag extract` требует `GEMINI_API_KEY` / `GOOGLE_API_KEY` (Gemini), `MOONSHOT_API_KEY` (Kimi), `ANTHROPIC_API_KEY` (Claude), `OPENAI_API_KEY` (OpenAI), `DEEPSEEK_API_KEY` (DeepSeek), запущенного экземпляра Ollama (`OLLAMA_BASE_URL`), учётных данных AWS через стандартную цепочку провайдеров (Bedrock: API-ключ не нужен, используется IAM) или бинарника `claude` CLI (Claude Code: API-ключ не нужен, используется ваша подписка Claude). Флаг `--dedup-llm` использует тот же ключ.
- **Резидентность данных**: `syag extract` автоматически определяет, какого провайдера использовать, по тому, какой API-ключ установлен (приоритет: Gemini → Kimi → Claude → OpenAI → DeepSeek → Azure → Bedrock → Ollama). Для кода с требованиями к резидентности данных используйте `--backend ollama` (полностью локально) или передавайте явный флаг `--backend`. Kimi (`MOONSHOT_API_KEY`) направляет на серверы Moonshot AI в Китае.
- **Нет телеметрии**, нет отслеживания использования, нет аналитики.
- **Журналирование запросов**: каждый вызов `syag query`, `syag path`, `syag explain` и MCP `query_graph` записывается в `~/.cache/syag-queries.log` в формате JSON Lines (метка времени, вопрос, корпус, возвращённые узлы, длительность). Полные ответы с подграфами по умолчанию **не** сохраняются. Установите `SYAG_QUERY_LOG_DISABLE=1`, чтобы отказаться, или `SYAG_QUERY_LOG=/dev/null`, чтобы заглушить без отключения кода.

---

## Устранение неполадок

Распространённые проблемы установки и извлечения и способы их решения: **[Устранение неполадок](../USER_GUIDE.md)**.

---

## Полный справочник команд

Каждая команда и флаг с примерами: **[Справочник CLI](../USER_GUIDE.md)**.

---

## Reference additions

See [the full technical reference](../REFERENCE.md) for additional labeling limits, query configuration, the latest CLI options and examples. Hosted features are outside the local release. The original translated technical material is adapted from the licensed donor; native-language review is pending. The bare install command defaults to Claude Code; select your platform explicitly. Set SYAG_BACKEND=none for deterministic code-only use, because a backend can be auto-detected. Prefer the local guide for the current tested workflow.
