# Syag — 快速开始

Syag 将本地源代码和文档转换为可查询的知识图谱，供开发者和编程助手使用。

## 安装

安装 Git 和 uv。软件包尚未发布到 PyPI，请使用官方源码。

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"
syag --help
~~~

## 本地分析

在项目目录中将 backend 设置为 none。代码分析不需要模型或付费 API。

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

## 查询与集成

将函数名替换为项目中的实际名称，只选择需要的集成。请验证结果。

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## 更多信息

可以配置本地 Ollama 处理文档。完整指南介绍 MCP、导出、更新和隐私。网站和托管服务尚未包含在此版本中。

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)

---

## 它能做什么

你开箱即得的内容：

| 能力 | 你会得到什么 |
|---|---|
| **连接最多的组件** | 一切都流经的概念 —— 图谱的枢纽（也称 *god nodes*） |
| **子系统** | 将图谱拆分为内聚的分组（Leiden *communities*），每组都附带一个不需 LLM 的标签 |
| **Cross-file links** | `calls` / `imports` / `inherits` / `mixes_in` 通过 tree-sitter AST 在 ~40 languages 间解析 |
| **Query, path, explain** | 问一个问题、追踪两个事物之间的路径，或解释某一个概念，全都针对 `graph.json` 进行 |
| **Rationale + doc refs** | `# NOTE:` / `# WHY:` 注释以及 ADR/RFC 引用会成为一等节点，并链接到代码 |
| **Beyond code** | 文档、PDF、图片以及视频/音频都会映射进同一张图谱 |
| **Local-first** | 代码在本地以 tree-sitter 解析（不使用 LLM，没有任何东西离开你的机器）；只有针对文档/媒体的语义处理会调用后端，而且仅在你有配置时 |

---

## 何时该使用 Syag

当你需要理解一个代码库，而不仅仅是逐文件读完它时，就该使用这张图谱：

| 场景 | 该问 Syag 什么 |
|---|---|
| 加入一个不熟悉的项目 | “解释各主要组件如何连接。” |
| 修改一个共享组件 | “追踪它的调用方与依赖关系。” |
| 调查一个 bug | “展示这个端点与存储之间的路径。” |
| 回顾此前的工作 | “找出相关的设计决策与笔记。” |

---

## 前置条件

| 需求 | 最低版本 | 检查 | 安装 |
|---|---|---|---|
| Python | 3.11.5–3.14 | `python --version` | [python.org](https://www.python.org/downloads/) |
| uv *(recommended)* | any | `uv --version` | `curl -LsSf https://astral.sh/uv/install.sh \| sh` |
| pipx *(alternative)* | any | `pipx --version` | `pip install pipx` |

**macOS 快速安装（Homebrew）：**
```bash
brew install python@3.12 uv
```

**Windows 快速安装：**
```powershell
winget install astral-sh.uv
```

**Ubuntu/Debian：**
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

然后运行一次 `syag install`。它会检测你运行的是哪个助手并注册该技能，因此不需要针对每个助手单独配置。打开你的 AI 助手并输入 `/syag .`

若要把助手技能安装到当前仓库，而不是你的用户配置文件，请加上 `--project`：

```bash
syag install --project
syag install --project --platform codex
```

以项目为范围的安装会写入当前目录之下，例如 `.claude/skills/syag/SKILL.md` 或 `.agents/skills/syag/SKILL.md`（外加一个技能会按需加载的 `references/` 附属文件），并会针对可提交的文件打印一条 `git add` 提示。支持以项目为范围安装的各平台命令都接受同一个标志，例如 `syag claude install --project` 或 `syag codex install --project`。

> [!TIP]
> 遇到 `command not found`、Mac/Windows 上的 `pip` 问题、PowerShell 引号问题、`uvx` 用法、git-hook 的 PATH 怪象，或严格模式吗？请见 **[Installation](../USER_GUIDE.md)** 与 **[Troubleshooting](../USER_GUIDE.md)**。

<details>
<summary><b>Pick your platform</b> (20+ assistants, click to expand)</summary>

| Platform | Install command |
|----------|----------------|
| Claude Code (Linux/Mac) | `syag install` |
| Claude Code (Windows) | `syag install` (auto-detected) or `syag install --platform windows` |
| CodeBuddy | `syag install --platform codebuddy` |
| Codex | `syag install --platform codex` （用 `$syag` 调用） |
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

Codex 用户还需要在 `~/.codex/config.toml` 的 `[features]` 下设置 `multi_agent = true` 以进行并行提取。CodeBuddy 使用与 Claude Code 相同的 Agent tool 与 PreToolUse hook 机制。Factory Droid 使用 `Task` tool 进行并行子代理派发。OpenClaw 与 Aider 使用顺序提取（这些平台上的并行代理支持仍处于早期阶段）。Trae 使用 Agent tool 进行并行子代理派发，且**不**支持 `PreToolUse` hook，因此 AGENTS.md 是常驻在线的机制。

`--platform agents`（别名 `--platform skills`）会指向通用的跨框架 [Agent-Skills](https://github.com/anthropics/skills) 位置：规范中以用户为全局的 `~/.agents/skills/`（由 `npx skills` 与符合规范的框架读取）用于全局安装，而 `./.agents/skills/` 用于项目（`--project`）安装。裸运行的 `syag install` 按设计保持单一平台（Claude Code）：当你希望该技能可被任何读取 `.agents/skills` 的框架发现时，请使用具名的 `agents` 平台。

Pi 没有 `PreToolUse` hook，因此 `syag pi guard install` 会注册一个原生 Pi 扩展（通过 Pi 自己的 `pi install <package directory>`），它会在 Pi 的 `read`、`grep`、`find` 以及搜索式 `bash` 调用之前运行已安装的 `syag hook-guard`。新鲜/陈旧图谱的判定，以及 `SYAG_HOOK_STRICT=1` 每会话一次的已索引读取拒绝，都来自同一套策略，因此 Pi 与 Claude Code 的 hook 行为一致；指引会以 `<system-reminder source="syag">` 引导消息送达。它需要 Pi 0.58.4 或更新版本：较早的版本会让一条引导消息跳过并行工具调用批次中其余的部分。该包随附在 Syag 安装中，因此请持久安装 Syag（`uv tool install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` 或 `pipx install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"`，而非 `uvx`），在安装或升级后重启 Pi，并以 `syag pi guard uninstall` 移除它。只有本地文件目标会被检查；该 hook 需要 `syag` 位于项目外部的绝对 `PATH` 条目上，被限定在两秒、256 KiB 输入/64 KiB 输出的调用范围内，并会在失败时放行。同一个包也会加载到 [Oh My Pi](https://github.com/can1357/oh-my-pi)：`omp plugin install "$(syag pi guard path)"`。所注册的路径包含 Python 版本与 venv，因此在变更任一者之后请重新运行 `syag pi guard install`，并以 `pi remove <old path>` 移除旧条目。

> Codex 使用 `$syag` 而非 `/syag`。

</details>

<details>
<summary><b>Optional extras</b> (install only what you need)</summary>

| Extra | What it adds | Install |
|---|---|---|
| `pdf` | PDF extraction | `uv tool install "syag[pdf] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `office` | `.docx` and `.xlsx` support | `uv tool install "syag[office] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `google` | Google Sheets rendering | `uv tool install "syag[google] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `video` | Video/audio transcription (faster-whisper + yt-dlp) | `uv tool install "syag[video] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `mcp` | MCP stdio server | `uv tool install "syag[mcp] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `neo4j` | Neo4j push support | `uv tool install "syag[neo4j] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `falkordb` | FalkorDB push support | `uv tool install "syag[falkordb] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `svg` | SVG graph export | `uv tool install "syag[svg] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `leiden` | Leiden community detection (graspologic on Python < 3.13; native backend on 3.13+) | `uv tool install "syag[leiden] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `ollama` | Ollama local inference | `uv tool install "syag[ollama] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `openai` | OpenAI / OpenAI-compatible APIs | `uv tool install "syag[openai] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `gemini` | Google Gemini API | `uv tool install "syag[gemini] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `anthropic` | Anthropic Claude API (`--backend claude`, uses `ANTHROPIC_API_KEY`) | `uv tool install "syag[anthropic] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `bedrock` | AWS Bedrock (uses IAM, no API key) | `uv tool install "syag[bedrock] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `azure` | Azure OpenAI Service (`--backend azure`, uses `AZURE_OPENAI_API_KEY` + `AZURE_OPENAI_ENDPOINT`) | `uv tool install "syag[openai] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `sql` | SQL schema extraction | `uv tool install "syag[sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `postgres` | Live PostgreSQL introspection (`--postgres DSN`) | `uv tool install "syag[postgres] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `dm` | BYOND DreamMaker `.dm`/`.dme` AST extraction (may need a C compiler + `python3-dev` if no wheel matches your platform) | `uv tool install "syag[dm] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `terraform` | Terraform / HCL `.tf`/`.tfvars`/`.hcl` AST extraction | `uv tool install "syag[terraform] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `pascal` | Pascal / Delphi `.pas`/`.dpr`/`.dpk`/`.inc` AST extraction (more accurate `calls`/`inherits` edges; falls back to a regex extractor when absent) | `uv tool install "syag[pascal] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `ocaml` | OCaml `.ml`/`.mli` AST extraction | `uv tool install "syag[ocaml] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `commonlisp` | Common Lisp `.lisp`/`.cl`/`.lsp`/`.asd` AST extraction | `uv tool install "syag[commonlisp] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `robot` | Robot Framework `.robot`/`.resource` extraction (suites, test cases, keywords, keyword-call and resource/library import edges) | `uv tool install "syag[robot] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `chinese` | Chinese query segmentation (jieba) | `uv tool install "syag[chinese] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `all` | Everything above | `uv tool install "syag[all] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |

</details>

---

## 让你的助手始终使用图谱

在构建图谱之后，在你的项目中运行一次这个：

在你的项目中运行一次 `syag <platform> install`，例如 `syag claude install` 或 `syag codex install`（或 `syag install --platform <name>`）。

这会写入一个小型配置文件，告诉你的助手在回答代码库问题时去查询知识图谱，偏好像 `syag query "<question>"` 这类限定范围的查询，而非读取整份报告或 grep 原始文件。

- **Hook 平台**（Claude Code、Gemini CLI）：一个 hook 会在搜索式工具调用之前（在 Claude Code 上，还会在通过 Read/Glob 工具逐一读取源文件之前）自动触发，将你的助手推向图谱路径。
- **指令文件平台**（Codex、OpenCode、Cursor 等）：持久化的指令文件（`AGENTS.md`、`.cursor/rules/` 等）提供相同的「查询优先」指引。

`GRAPH_REPORT.md` 仍可用于广泛的架构审查。

各平台究竟会写入哪些文件（CodeBuddy 的 `CODEBUDDY.md` + `PreToolUse` hooks、Codex 的 `AGENTS.md`、Kilo 的原生 `.kilo` 插件、Cursor 的 `alwaysApply` 规则等），在 **[Always-on setup](../USER_GUIDE.md)** 中有说明。

若要一次从所有平台移除 syag：`syag uninstall`（加上 `--purge` 也会删除 `syag-out/`）。或使用各平台的命令（例如 `syag claude uninstall`）。

### 用 CLI 技能还是 MCP 说明？

由 `syag install` 安装的指令，与随 Syag MCP 连接所提供的指令，描述的是查询图谱的不同方式：

| Setup | Guidance to use | Query access |
|---|---|---|
| 本地 CLI 与已安装的助手技能 | 由 `syag install` 写入的平台指令 | 对本地图谱（默认为 `syag-out/`）运行 `syag query`、`syag path` 与 `syag explain`。 |
| 已连接的 Syag MCP 服务器 | 该连接的指令与该服务器所列出的工具 | 针对该连接所服务的图谱调用所列出的 MCP 工具。工具名称与说明来自该服务器。 |

两者都鼓励在广泛的源代码搜索之前先进行限定范围的图谱查询。请选择与你助手实际可访问之工具相符的指令；两个区块都没有为你助手的指令文件建立一条普适的优先级规则。如果你同时使用这两种集成，请辨明各自查询的是哪张图谱，并选定一条主要查询路径，而不是把两个无条件的指令区块都复制进 `AGENTS.md`。

`syag install` 安装的是本地助手集成；它并不会建立 MCP 连接。一个 MCP 客户端不需要运行本地 CLI 查询即可使用其所连接的服务器。本地托管的服务器仍需要它自己的 Syag 安装与图谱，而托管的连接所服务的图谱可能并不存在于客户端的工作目录中。如果预期的工具不见了，请检查相关的 CLI 安装或 MCP 连接，而不是把另一种设置的指令当成可互换的来用。

---

## 通过 MCP 连接你的代理

Install the local MCP extra from the official source. Configure the client with the absolute path to the installed `syag-mcp` executable and `--graph /absolute/project/syag-out/graph.json`. No hosted account is required. For OpenCode 2.x, see the [release notes](https://github.com/TheHalfMoon/Syag/releases/tag/v0.1.0) and the local guide.

| 工具 | 它的作用 |
|---|---|
| `query_graph` | 用自然语言提一个问题，取回相关的子图 |
| `shortest_path` | 追踪两个节点如何相连 |
| `get_node` / `get_neighbors` | 查找一个节点以及它所接触的内容 |
| `get_community` / `god_nodes` | 检测到的社区，以及连接最多的枢纽 |
| `get_section` | 读取图谱中一个带标签的区域 |
| `graph_stats` | 图谱的规模、语言以及边的细分 |

该服务器还暴露了 PR 工具（`list_prs`、`get_pr_impact`、`triage_prs`），让你的代理能够在带有图谱上下文的情况下审查 pull request。

---

## 报告里有什么

`GRAPH_REPORT.md` 汇总了连接最多的组件、子系统与关键路径，供广泛的架构审查之用。图谱如何构建以及它包含什么：**[How syag works](../USER_GUIDE.md)**。

---

## 它能处理哪些文件：~40 languages

syag 在本地以 tree-sitter AST 解析 ~40 programming languages，并通过一次可选的语义处理映射文档、PDF、图片与音频/视频。完整清单：**[Supported inputs](../USER_GUIDE.md)**。

---

## 常用命令

```bash
/syag .                        # build graph for current folder
/syag ./docs --update          # re-extract only changed files
/syag . --cluster-only         # rerun clustering without re-extracting
/syag . --cluster-only --resolution 1.5      # 更细粒度的子系统
/syag . --cluster-only --exclude-hubs 99     # 从连接最多的组件排名中抑制工具类超级枢纽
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
syag prs --conflicts           # 共享图谱子系统的 PR：合并顺序风险
```

请见下方的[完整命令参考](#full-command-reference)。

---

## 忽略文件

syag 会遵循 `.gitignore`，并支持 `--exclude` 模式以及项目级别的 `.syagignore`。细节：**[Configuration](../USER_GUIDE.md)**。

## 项目配置

在扫描根目录创建一个 `.syagrc`，用来存放属于项目而非单次运行的设置。每行一个 `key=value`；以 `#` 开头的行是注释。

**有歧义的扩展名。** 有些扩展名在不同项目中代表不同语言：`.inc` 在 pfSense 上是 PHP、在 Delphi 树中是 Pascal、在别处则是 SQL 或汇编；`.h` 是 C 或 C++；`.m` 是 Objective-C 或 MATLAB。syag 必须选定一个全局默认值，而当它选错时，文件并不会失败：它会以错误的语言解析并产生少数附带的节点，因此图谱看起来像是有内容，但真正的符号却缺失了。请声明该扩展名在你 repo 中的含义：

```
# .syagrc
# A language name:
language.inc=php
# Or an extension syag already knows:
language.tpl=.ts
# Baked into the git hooks (see Team setup):
viz_node_limit=0
```

这项声明会贯穿分类、提取器选择、文法与解析、导入、`syag watch` 以及 AST 缓存（在不同语言下重新解析的文件绝不会重用旧条目），而 `extract`、`update`、hooks、MCP 服务器以及 `/syag` 技能都会读取同一份 `.syagrc`。输入错误会在 stderr 上被报告一次，然后扫描会以默认值继续进行。声明如何与缓存、增量重建以及导入解析交互：**[Configuration](../USER_GUIDE.md)**。

---

## 团队设置

提交或分享图谱，让你的整个团队查询相同的上下文，并在有图谱上下文的情况下审查 pull request。请见 **[Share context with your team](../USER_GUIDE.md)** 与 **[Review pull requests](../USER_GUIDE.md)**。

---

## 直接使用图谱

除了你的 AI 助手之外，你也可以用 `syag query`、`syag path` 与 `syag explain` 直接从 CLI 查询 `graph.json`。一个符合多个节点的名称会被拒绝，并列出候选项而非擅自猜测。脚本可以从退出码读取结果：`0` 代表有答案，`3` 代表名称有歧义，`4` 代表没有符合的节点。请见 **[Ask better graph questions](../USER_GUIDE.md)** 与 **[query reference](../USER_GUIDE.md)**。

---

## 环境变量

后端、API key、hook 行为与调优都由环境变量控制。完整表格：**[Configuration](../USER_GUIDE.md)**。

---

## 隐私

- **代码文件**：通过 tree-sitter 在本地处理。没有任何东西离开你的机器。纯代码的语料不需要 API key：`syag extract` 会完全离线运行。在混合的 repo 上，加上 `--code-only` 就能只索引代码，并跳过那些原本会需要 LLM 的文档/PDF/图片。
- **视频 / 音频**：以 faster-whisper 在本地转录。没有任何东西离开你的机器。
- **文档、PDF、图片**：会送往你的 AI 助手做语义提取（通过 `/syag` 技能，使用你 IDE 会话所运行的任何模型）。无头的 `syag extract` 需要 `GEMINI_API_KEY` / `GOOGLE_API_KEY`（Gemini）、`MOONSHOT_API_KEY`（Kimi）、`ANTHROPIC_API_KEY`（Claude）、`OPENAI_API_KEY`（OpenAI）、`DEEPSEEK_API_KEY`（DeepSeek）、一个运行中的 Ollama 实例（`OLLAMA_BASE_URL`）、通过标准提供者链获取的 AWS 凭证（Bedrock，不需 API key，使用 IAM），或是 `claude` CLI 二进制文件（Claude Code，不需 API key，使用你的 Claude 订阅）。`--dedup-llm` 标志使用同一把 key。
- **数据驻留**：`syag extract` 会根据设置了哪一把 API key 自动检测要使用哪个提供者（优先级：Gemini → Kimi → Claude → OpenAI → DeepSeek → Azure → Bedrock → Ollama）。对于有数据驻留要求的代码，请使用 `--backend ollama`（完全在本地）或传入一个明确的 `--backend` 标志。Kimi（`MOONSHOT_API_KEY`）会路由到位于中国的 Moonshot AI 服务器。
- **没有遥测**，没有使用情况追踪，没有分析。
- **查询日志**：每一次 `syag query`、`syag path`、`syag explain` 以及 MCP `query_graph` 调用都会以 JSON Lines 格式记录到 `~/.cache/syag-queries.log`（时间戳、问题、语料、返回的节点、耗时）。完整的子图响应默认**不会**被存储。设置 `SYAG_QUERY_LOG_DISABLE=1` 以退出，或设置 `SYAG_QUERY_LOG=/dev/null` 以在不停用代码路径的情况下静音。

---

## 疑难解答

常见的安装与提取问题及其修正：**[Troubleshooting](../USER_GUIDE.md)**。

---

## 完整命令参考

每一个命令与标志，附带示例：**[CLI reference](../USER_GUIDE.md)**。

---

## Reference additions

See [the full technical reference](../REFERENCE.md) for additional labeling limits, query configuration, the latest CLI options and examples. Hosted features are outside the local release. The original translated technical material is adapted from the licensed donor; native-language review is pending. The bare install command defaults to Claude Code; select your platform explicitly. Set SYAG_BACKEND=none for deterministic code-only use, because a backend can be auto-detected. Prefer the local guide for the current tested workflow.
