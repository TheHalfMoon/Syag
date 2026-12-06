# Syag — Швидкий старт

Syag перетворює локальний вихідний код і документи на граф знань із пошуком для розробників та помічників програмування.

## Встановлення

Встановіть Git і uv. Пакет ще не опубліковано в PyPI; використовуйте офіційне джерело.

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"
syag --help
~~~

## Локальний аналіз

У каталозі проєкту встановіть backend у none. Для аналізу коду не потрібні модель або платний API.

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

## Пошук та інтеграція

Замініть назви функцій назвами зі свого проєкту й оберіть лише потрібну інтеграцію. Перевіряйте результати.

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## Докладніше

Для документів можна налаштувати локальний Ollama. Повний посібник охоплює MCP, експорт, оновлення й конфіденційність. Вебсайт і розміщений сервіс ще не включено.

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)

---

## Що це робить

Що ви отримуєте з коробки:

| Можливість | Що ви отримуєте |
|---|---|
| **Найбільш звʼязані компоненти** | Поняття, через які проходить усе — хаби графа (також відомі як *god nodes*) |
| **Підсистеми** | Граф, розділений на згуртовані групи (Leiden *communities*), кожна з міткою без LLM |
| **Міжфайлові звʼязки** | `calls` / `imports` / `inherits` / `mixes_in`, розвʼязані між ~40 мовами через tree-sitter AST |
| **Запит, шлях, пояснення** | Поставте питання, простежте шлях між двома речами або поясніть одне поняття, усе проти `graph.json` |
| **Обґрунтування + посилання на документи** | Коментарі `# NOTE:` / `# WHY:` та цитати ADR/RFC стають повноцінними вузлами, повʼязаними з кодом |
| **Поза межами коду** | Документи, PDF, зображення та відео/аудіо - усе відображається в той самий граф |
| **Локальний пріоритет** | Код розбирається локально за допомогою tree-sitter (без LLM, нічого не залишає вашу машину); лише семантичний прохід над документами/медіа звертається до бекенду, і тільки якщо ви його налаштуєте |

---

## Коли звертатися до Syag

Звертайтеся до графа, коли потрібно зрозуміти кодову базу, а не просто прочитати її:

| Ситуація | Що запитати в Syag |
|---|---|
| Приєднання до незнайомого проєкту | «Поясніть, як зʼєднуються основні компоненти.» |
| Зміна спільного компонента | «Простежте тих, хто його викликає, та залежності.» |
| Розслідування бага | «Покажіть шлях між цією кінцевою точкою та сховищем.» |
| Повернення до попередньої роботи | «Знайдіть відповідні проєктні рішення та нотатки.» |

---

## Передумови

| Вимога | Мінімум | Перевірка | Встановлення |
|---|---|---|---|
| Python | 3.11.5–3.14 | `python --version` | [python.org](https://www.python.org/downloads/) |
| uv *(рекомендовано)* | будь-яка | `uv --version` | `curl -LsSf https://astral.sh/uv/install.sh \| sh` |
| pipx *(альтернатива)* | будь-яка | `pipx --version` | `pip install pipx` |

**Швидке встановлення на macOS (Homebrew):**
```bash
brew install python@3.12 uv
```

**Швидке встановлення на Windows:**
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

Потім один раз запустіть `syag install`. Він визначає, якого асистента ви використовуєте, і реєструє скіл, тож немає потреби в налаштуванні для кожного асистента. Відкрийте свого AI-асистента та введіть `/syag .`

Щоб встановити скіл асистента в поточний репозиторій замість вашого
профілю користувача, додайте `--project`:

```bash
syag install --project
syag install --project --platform codex
```

Встановлення в межах проєкту записуються в поточний каталог, наприклад
`.claude/skills/syag/SKILL.md` або `.agents/skills/syag/SKILL.md` (плюс
sidecar `references/`, який скіл завантажує на вимогу), і
виводять підказку `git add` для файлів, які можна закомітити.
Команди для конкретних платформ, що підтримують встановлення в межах проєкту, приймають той самий прапорець,
наприклад `syag claude install --project` або `syag codex install --project`.

> [!TIP]
> Стикаєтеся з `command not found`, проблемою `pip` на Mac/Windows, екрануванням у PowerShell, використанням `uvx`, особливостями PATH у git-хуках або суворим режимом? Дивіться **[Встановлення](../USER_GUIDE.md)** та **[Усунення несправностей](../USER_GUIDE.md)**.

<details>
<summary><b>Оберіть свою платформу</b> (20+ асистентів, натисніть, щоб розгорнути)</summary>

| Платформа | Команда встановлення |
|----------|----------------|
| Claude Code (Linux/Mac) | `syag install` |
| Claude Code (Windows) | `syag install` (auto-detected) or `syag install --platform windows` |
| CodeBuddy | `syag install --platform codebuddy` |
| Codex | `syag install --platform codex` (викликається через `$syag`) |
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
| Pi coding agent | `syag install --platform pi`, plus `syag pi guard install` for the native guard |
| Cursor | `syag cursor install` |
| Devin CLI | `syag devin install` |
| Google Antigravity | `syag antigravity install` |

Користувачам Codex також потрібно `multi_agent = true` у секції `[features]` в `~/.codex/config.toml` для паралельного вилучення. CodeBuddy використовує той самий механізм інструмента Agent та хука PreToolUse, що й Claude Code. Factory Droid використовує інструмент `Task` для паралельної диспетчеризації субагентів. OpenClaw та Aider використовують послідовне вилучення (підтримка паралельних агентів на цих платформах ще на ранній стадії). Trae використовує інструмент Agent для паралельної диспетчеризації субагентів і **не** підтримує хуки `PreToolUse`, тож AGENTS.md є завжди активним механізмом.

`--platform agents` (alias `--platform skills`) націлюється на загальні крос-фреймворкові розташування [Agent-Skills](https://github.com/anthropics/skills): визначене специфікацією глобальне для користувача `~/.agents/skills/` (читається `npx skills` та фреймворками, сумісними зі специфікацією) для глобального встановлення, та `./.agents/skills/` для встановлення в межах проєкту (`--project`). Голий `syag install` залишається одноплатформним (Claude Code) за задумом: використовуйте іменовану платформу `agents`, коли хочете, щоб скіл був виявним будь-яким фреймворком, що читає `.agents/skills`.

Pi не має хука `PreToolUse`, тож `syag pi guard install` реєструє нативне розширення Pi (через власний `pi install <package directory>` від Pi), яке запускає встановлений `syag hook-guard` перед викликами `read`, `grep`, `find` та пошуковими викликами `bash` від Pi. Рішення про свіжий/застарілий граф та заборона читання проіндексованого раз на сесію `SYAG_HOOK_STRICT=1` походять з тієї самої політики, тож Pi відповідає поведінці хуків Claude Code; настанови надходять як steering-повідомлення `<system-reminder source="syag">`. Потрібен Pi 0.58.4 або новіший: раніші версії дозволяли steering-повідомленню пропускати решту пакета паралельних викликів інструментів. Пакет постачається всередині встановлення Syag, тож встановлюйте Syag стало (`uv tool install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` or `pipx install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"`, not `uvx`), перезапустіть Pi після встановлення чи оновлення та видаліть його за допомогою `syag pi guard uninstall`. Перевіряються лише локальні файлові цілі; хуку потрібен `syag` на абсолютному записі `PATH` поза межами проєкту, він обмежений викликом на дві секунди, 256 KiB-вхід/64 KiB-вихід та відмовляє відкрито. Той самий пакет також завантажується в [Oh My Pi](https://github.com/can1357/oh-my-pi): `omp plugin install "$(syag pi guard path)"`. Зареєстрований шлях містить версію Python та venv, тож повторно запустіть `syag pi guard install` після зміни будь-чого з них і видаліть старий запис за допомогою `pi remove <old path>`.

> Codex використовує `$syag` замість `/syag`.

</details>

<details>
<summary><b>Додаткові розширення</b> (встановлюйте лише те, що вам потрібно)</summary>

| Розширення | Що воно додає | Встановлення |
|---|---|---|
| `pdf` | Вилучення PDF | `uv tool install "syag[pdf] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `office` | Підтримка `.docx` та `.xlsx` | `uv tool install "syag[office] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `google` | Рендеринг Google Sheets | `uv tool install "syag[google] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `video` | Транскрипція відео/аудіо (faster-whisper + yt-dlp) | `uv tool install "syag[video] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `mcp` | MCP stdio-сервер | `uv tool install "syag[mcp] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `neo4j` | Підтримка push у Neo4j | `uv tool install "syag[neo4j] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `falkordb` | Підтримка push у FalkorDB | `uv tool install "syag[falkordb] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `svg` | Експорт графа в SVG | `uv tool install "syag[svg] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `leiden` | Виявлення спільнот Leiden (graspologic на Python < 3.13; нативний бекенд на 3.13+) | `uv tool install "syag[leiden] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `ollama` | Локальний інференс Ollama | `uv tool install "syag[ollama] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `openai` | OpenAI / OpenAI-сумісні API | `uv tool install "syag[openai] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `gemini` | API Google Gemini | `uv tool install "syag[gemini] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `anthropic` | API Anthropic Claude (`--backend claude`, uses `ANTHROPIC_API_KEY`) | `uv tool install "syag[anthropic] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `bedrock` | AWS Bedrock (uses IAM, no API key) | `uv tool install "syag[bedrock] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `azure` | Azure OpenAI Service (`--backend azure`, uses `AZURE_OPENAI_API_KEY` + `AZURE_OPENAI_ENDPOINT`) | `uv tool install "syag[openai] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `sql` | Вилучення схеми SQL | `uv tool install "syag[sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `postgres` | Жива інтроспекція PostgreSQL (`--postgres DSN`) | `uv tool install "syag[postgres] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `dm` | Вилучення AST BYOND DreamMaker `.dm`/`.dme` (може знадобитися компілятор C + `python3-dev`, якщо немає підхожого wheel для вашої платформи) | `uv tool install "syag[dm] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `terraform` | Вилучення AST Terraform / HCL `.tf`/`.tfvars`/`.hcl` | `uv tool install "syag[terraform] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `pascal` | Вилучення AST Pascal / Delphi `.pas`/`.dpr`/`.dpk`/`.inc` (точніші ребра `calls`/`inherits`; повертається до regex-екстрактора за відсутності) | `uv tool install "syag[pascal] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `ocaml` | Вилучення AST OCaml `.ml`/`.mli` | `uv tool install "syag[ocaml] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `commonlisp` | Вилучення AST Common Lisp `.lisp`/`.cl`/`.lsp`/`.asd` | `uv tool install "syag[commonlisp] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `robot` | Вилучення Robot Framework `.robot`/`.resource` (набори, тест-кейси, ключові слова, ребра виклику ключових слів та імпорту ресурсів/бібліотек) | `uv tool install "syag[robot] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `chinese` | Сегментація запитів китайською (jieba) | `uv tool install "syag[chinese] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `all` | Усе вищеперелічене | `uv tool install "syag[all] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |

</details>

---

## Зробіть так, щоб ваш асистент завжди використовував граф

Запустіть це один раз у вашому проєкті після побудови графа:

Запустіть `syag <platform> install` один раз у вашому проєкті, наприклад `syag claude install` або `syag codex install` (or `syag install --platform <name>`).

Це записує невеликий файл конфігурації, який повідомляє вашому асистенту звертатися до графа знань для запитань щодо кодової бази, віддаючи перевагу обмеженим запитам на кшталт `syag query "<question>"` над читанням повного звіту чи грепанням сирих файлів.

- **Платформи з хуками** (Claude Code, Gemini CLI): хук спрацьовує автоматично перед пошуковими викликами інструментів (і, на Claude Code, перед читанням джерельних файлів по одному через інструменти Read/Glob) та підштовхує вашого асистента до шляху графа.
- **Платформи з файлами інструкцій** (Codex, OpenCode, Cursor тощо): постійні файли інструкцій (`AGENTS.md`, `.cursor/rules/` тощо) надають ту саму настанову "спочатку запит".

`GRAPH_REPORT.md` досі доступний для широкого огляду архітектури.

Які саме файли записує кожна платформа (CodeBuddy's `CODEBUDDY.md` + `PreToolUse` hooks, Codex's `AGENTS.md`, нативний плагін Kilo `.kilo`, правило Cursor `alwaysApply` тощо) описано в **[Always-on setup](../USER_GUIDE.md)**.

Щоб видалити syag з усіх платформ одразу: `syag uninstall` (додайте `--purge`, щоб також видалити `syag-out/`). Або використайте команду для конкретної платформи (наприклад, `syag claude uninstall`).

### Скіли CLI чи інструкції MCP?

Інструкції, встановлені `syag install`, та ті, що постачаються зі зʼєднанням Syag MCP, описують різні способи запиту графа:

| Налаштування | Настанова до використання | Доступ до запитів |
|---|---|---|
| Локальний CLI та встановлений скіл асистента | Інструкції платформи, записані `syag install` | Запустіть `syag query`, `syag path` та `syag explain` проти локального графа (`syag-out/` by default). |
| Підключений сервер Syag MCP | Інструкції зʼєднання та інструменти, перелічені тим сервером | Викликайте перелічені інструменти MCP проти графа, що обслуговується цим зʼєднанням. Назви та описи інструментів походять від сервера. |

Обидва заохочують обмежені запити графа перед широкими пошуками в джерелах. Оберіть інструкції, що відповідають інструментам, до яких ваш асистент дійсно має доступ; жоден блок не встановлює універсального правила пріоритету для файлів інструкцій вашого асистента. Якщо ви використовуєте обидві інтеграції, визначте, який граф запитує кожна, та оберіть основний шлях запитів замість копіювання двох безумовних блоків інструкцій у `AGENTS.md`.

`syag install` встановлює локальну інтеграцію асистента; він не встановлює зʼєднання MCP. Клієнту MCP не потрібно запускати локальні запити CLI, щоб використовувати свій підключений сервер. Локально розміщеному серверу досі потрібні власне встановлення Syag та граф, тоді як розміщене зʼєднання може обслуговувати граф, якого немає в робочому каталозі клієнта. Якщо очікувані інструменти відсутні, перевірте відповідне встановлення CLI чи зʼєднання MCP, а не ставтеся до інструкцій іншого налаштування як до взаємозамінних.

---

## Підключіть свого агента через MCP

Install the local MCP extra from the official source. Configure the client with the absolute path to the installed `syag-mcp` executable and `--graph /absolute/project/syag-out/graph.json`. No hosted account is required. For OpenCode 2.x, see the [release notes](https://github.com/TheHalfMoon/Syag/releases/tag/v0.1.0) and the local guide.

| Інструмент | Що він робить |
|---|---|
| `query_graph` | Поставте питання звичайною мовою й отримайте релевантний підграф |
| `shortest_path` | Простежте, як зʼєднуються два вузли |
| `get_node` / `get_neighbors` | Знайдіть вузол і те, чого він торкається |
| `get_community` / `god_nodes` | Виявлені кластери та найбільш звʼязані хаби |
| `get_section` | Прочитайте позначену область графа |
| `graph_stats` | Розмір, мови та розбивка ребер графа |

Сервер також надає інструментарій для PR (`list_prs`, `get_pr_impact`, `triage_prs`), тож ваш агент може робити рев'ю pull-запитів з контекстом графа.

---

## Що є у звіті

`GRAPH_REPORT.md` узагальнює найбільш звʼязані компоненти, підсистеми та ключові шляхи для широкого огляду архітектури. Як будується граф і що він містить: **[Як працює syag](../USER_GUIDE.md)**.

---

## Які файли він обробляє: ~40 languages

syag розбирає ~40 мов програмування локально за допомогою tree-sitter AST та відображає документи, PDF, зображення й аудіо/відео через опціональний семантичний прохід. Повний список: **[Підтримувані вхідні дані](../USER_GUIDE.md)**.

---

## Поширені команди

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

Дивіться [повний довідник команд](#full-command-reference) нижче.

---

## Ігнорування файлів

syag шанує `.gitignore` та підтримує шаблони `--exclude` і проєктний `.syagignore`. Деталі: **[Конфігурація](../USER_GUIDE.md)**.

## Конфігурація проєкту

Створіть `.syagrc` у корені сканування для налаштувань, що належать проєкту, а не одному запуску. Один `key=value` на рядок; рядки, що починаються з `#`, є коментарями.

**Неоднозначні розширення.** Деякі розширення означають різні мови в різних проєктах: `.inc` - це PHP на pfSense, Pascal у дереві Delphi, SQL або асемблер в інших місцях; `.h` - це C або C++; `.m` - це Objective-C або MATLAB. syag має обрати один глобальний default, і коли він обирає неправильно, файл не зазнає збою: він розбирається як неправильна мова та дає жменю випадкових вузлів, тож граф виглядає заповненим, тоді як справжні символи відсутні. Оголосіть, що означає розширення у вашому репозиторії:

```
# .syagrc
# A language name:
language.inc=php
# Or an extension syag already knows:
language.tpl=.ts
# Baked into the git hooks (see Team setup):
viz_node_limit=0
```

Оголошення проходить через класифікацію, вибір екстрактора, граматику та розвʼязання, імпорти, `syag watch` та кеш AST (файл, повторно розібраний під іншою мовою, ніколи не перевикористовує старий запис), і той самий `.syagrc` читається `extract`, `update`, хуками, сервером MCP та скілом `/syag`. Про помилку друку повідомляється один раз у stderr, і сканування продовжується з defaults. Як оголошення взаємодіють з кешуванням, інкрементними перебудовами та розвʼязанням імпортів: **[Конфігурація](../USER_GUIDE.md)**.

---

## Налаштування для команди

Закомітьте або поділіться графом, щоб уся ваша команда запитувала той самий контекст, та робіть рев'ю pull-запитів з контекстом графа. Дивіться **[Поділіться контекстом зі своєю командою](../USER_GUIDE.md)** та **[Рев'ю pull-запитів](../USER_GUIDE.md)**.

---

## Використання графа напряму

Окрім вашого AI-асистента, запитуйте `graph.json` прямо з CLI за допомогою `syag query`, `syag path` та `syag explain`. Назва, що збігається з кількома вузлами, відхиляється з переліченими кандидатами, а не вгадується. Скрипти можуть прочитати результат з коду виходу: `0` - відповідь, `3` - неоднозначна назва, `4` - немає відповідного вузла. Дивіться **[Ставте кращі запитання до графа](../USER_GUIDE.md)** та **[довідник запитів](../USER_GUIDE.md)**.

---

## Змінні середовища

Бекенди, ключі API, поведінка хуків та налаштування керуються змінними середовища. Повна таблиця: **[Конфігурація](../USER_GUIDE.md)**.

---

## Приватність

- **Файли коду**: обробляються локально через tree-sitter. Нічого не залишає вашу машину. Корпус лише з коду не потребує ключа API: `syag extract` працює повністю офлайн. На змішаному репозиторії додайте `--code-only`, щоб проіндексувати лише код і пропустити документи/PDF/зображення, яким інакше знадобився б LLM.
- **Відео / аудіо**: транскрибуються локально за допомогою faster-whisper. Нічого не залишає вашу машину.
- **Документи, PDF, зображення**: надсилаються вашому AI-асистенту для семантичного вилучення (через скіл `/syag`, використовуючи будь-яку модель, що працює у вашій IDE-сесії). Безголовий `syag extract` потребує `GEMINI_API_KEY` / `GOOGLE_API_KEY` (Gemini), `MOONSHOT_API_KEY` (Kimi), `ANTHROPIC_API_KEY` (Claude), `OPENAI_API_KEY` (OpenAI), `DEEPSEEK_API_KEY` (DeepSeek), запущеного екземпляра Ollama (`OLLAMA_BASE_URL`), облікових даних AWS через стандартний ланцюжок провайдерів (Bedrock - no API key needed, uses IAM) або бінарника `claude` CLI (Claude Code - no API key needed, uses your Claude subscription). Прапорець `--dedup-llm` використовує той самий ключ.
- **Резидентність даних**: `syag extract` автоматично визначає, якого провайдера використовувати, за тим, який ключ API встановлено (priority: Gemini → Kimi → Claude → OpenAI → DeepSeek → Azure → Bedrock → Ollama). Для коду з вимогами до резидентності даних використовуйте `--backend ollama` (повністю локально) або передайте явний прапорець `--backend`. Kimi (`MOONSHOT_API_KEY`) маршрутизує на сервери Moonshot AI в Китаї.
- **Жодної телеметрії**, жодного відстеження використання, жодної аналітики.
- **Логування запитів**: кожен виклик `syag query`, `syag path`, `syag explain` та MCP `query_graph` логується у `~/.cache/syag-queries.log` у форматі JSON Lines (мітка часу, запитання, корпус, повернуті вузли, тривалість). Повні відповіді підграфа **не** зберігаються за замовчуванням. Встановіть `SYAG_QUERY_LOG_DISABLE=1`, щоб відмовитися, або `SYAG_QUERY_LOG=/dev/null`, щоб вимкнути без відключення шляху коду.

---

## Усунення несправностей

Поширені проблеми встановлення та вилучення та їх виправлення: **[Усунення несправностей](../USER_GUIDE.md)**.

---

## Повний довідник команд

Кожна команда та прапорець, з прикладами: **[Довідник CLI](../USER_GUIDE.md)**.

---

## Reference additions

See [the full technical reference](../REFERENCE.md) for additional labeling limits, query configuration, the latest CLI options and examples. Hosted features are outside the local release. The original translated technical material is adapted from the licensed donor; native-language review is pending. The bare install command defaults to Claude Code; select your platform explicitly. Set SYAG_BACKEND=none for deterministic code-only use, because a backend can be auto-detected. Prefer the local guide for the current tested workflow.
