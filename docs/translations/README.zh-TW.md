# Syag — 快速開始

Syag 將本機原始碼與文件轉換為可查詢的知識圖譜，供開發者與程式設計助理使用。

## 安裝

安裝 Git 和 uv。套件尚未發佈至 PyPI，請使用官方原始碼。

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"
syag --help
~~~

## 本機分析

在專案目錄中將 backend 設為 none。程式碼分析不需要模型或付費 API。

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

## 查詢與整合

將函式名稱替換為專案中的實際名稱，只選擇需要的整合。請驗證結果。

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## 更多資訊

可以設定本機 Ollama 處理文件。完整指南介紹 MCP、匯出、更新與隱私。網站與託管服務尚未包含在此版本中。

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)

---

## 它能做什麼

開箱即用你能得到的：

| 能力 | 你能得到什麼 |
|---|---|
| **連接最多的元件** | 一切都流經的概念 —— 圖譜的樞紐（也稱 *god nodes*） |
| **子系統** | 將圖譜拆分為內聚的分組（Leiden *communities*），每組都帶有一個無需 LLM 的標籤 |
| **Cross-file links** | `calls` / `imports` / `inherits` / `mixes_in` 透過 tree-sitter AST 在 ~40 languages 之間解析 |
| **Query, path, explain** | 問一個問題，追蹤兩個事物之間的路徑，或解釋某一個概念，全部針對 `graph.json` 進行 |
| **Rationale + doc refs** | `# NOTE:` / `# WHY:` 註解以及 ADR/RFC 引用成為與程式碼相連的一級節點 |
| **Beyond code** | 文件、PDF、圖片和影片/音訊全部映射進同一張圖 |
| **Local-first** | 程式碼以 tree-sitter 在本地解析（無 LLM，沒有任何內容離開你的機器）；只有對文件/媒體的語意處理才會呼叫後端，而且只在你設定了後端時才會 |

---

## 何時該使用 Syag

當你需要理解一個程式碼庫，而不只是逐一讀過它時，就該使用這張圖譜：

| 情境 | 該問 Syag 什麼 |
|---|---|
| 加入一個不熟悉的專案 | “解釋各主要元件如何連接。” |
| 變更一個共享元件 | “追蹤它的呼叫方與相依關係。” |
| 調查一個 bug | “顯示這個端點與儲存之間的路徑。” |
| 回顧先前的工作 | “找出相關的設計決策與筆記。” |

---

## 前置需求

| 需求 | 最低 | 檢查 | 安裝 |
|---|---|---|---|
| Python | 3.11.5–3.14 | `python --version` | [python.org](https://www.python.org/downloads/) |
| uv *(recommended)* | any | `uv --version` | `curl -LsSf https://astral.sh/uv/install.sh \| sh` |
| pipx *(alternative)* | any | `pipx --version` | `pip install pipx` |

**macOS 快速安裝（Homebrew）：**
```bash
brew install python@3.12 uv
```

**Windows 快速安裝：**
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

然後執行一次 `syag install`。它會偵測你執行的是哪個助理並註冊該技能，因此無需針對每個助理分別設定。打開你的 AI 助理並輸入 `/syag .`

要把助理技能安裝到目前的儲存庫而不是你的使用者設定中，加上 `--project`：

```bash
syag install --project
syag install --project --platform codex
```

專案範圍的安裝會寫入目前目錄下，例如 `.claude/skills/syag/SKILL.md` 或 `.agents/skills/syag/SKILL.md`（外加一個技能按需載入的 `references/` 附屬目錄），並為可以提交的檔案印出一條 `git add` 提示。支援專案範圍安裝的各平台命令接受同樣的旗標，例如 `syag claude install --project` 或 `syag codex install --project`。

> [!TIP]
> 遇到 `command not found`、Mac/Windows 上的 `pip` 問題、PowerShell 引號問題、`uvx` 用法、git 掛鉤的 PATH 問題，或嚴格模式？見 **[Installation](../USER_GUIDE.md)** 和 **[Troubleshooting](../USER_GUIDE.md)**。

<details>
<summary><b>Pick your platform</b> (20+ assistants, click to expand)</summary>

| Platform | Install command |
|----------|----------------|
| Claude Code (Linux/Mac) | `syag install` |
| Claude Code (Windows) | `syag install` (auto-detected) or `syag install --platform windows` |
| CodeBuddy | `syag install --platform codebuddy` |
| Codex | `syag install --platform codex` （用 `$syag` 呼叫） |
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

Codex 使用者還需要在 `~/.codex/config.toml` 的 `[features]` 下設定 `multi_agent = true` 以進行平行提取。CodeBuddy 使用與 Claude Code 相同的 Agent 工具和 PreToolUse 掛鉤機制。Factory Droid 使用 `Task` 工具來平行派發子代理。OpenClaw 和 Aider 使用循序提取（這些平台上的平行代理支援仍處於早期階段）。Trae 使用 Agent 工具來平行派發子代理，並且**不**支援 `PreToolUse` 掛鉤，所以 AGENTS.md 是其常駐機制。

`--platform agents`（別名 `--platform skills`）針對通用的跨框架 [Agent-Skills](https://github.com/anthropics/skills) 位置：規範定義的使用者全域目錄 `~/.agents/skills/`（由 `npx skills` 和符合規範的框架讀取）用於全域安裝，而 `./.agents/skills/` 用於專案（`--project`）安裝。裸的 `syag install` 按設計仍然是單平台（Claude Code）：當你希望該技能能被任何讀取 `.agents/skills` 的框架發現時，使用具名的 `agents` 平台。

Pi 沒有 `PreToolUse` 掛鉤，因此 `syag pi guard install` 會註冊一個原生 Pi 擴充（透過 Pi 自己的 `pi install <package directory>`），它會在 Pi 的 `read`、`grep`、`find` 和搜尋類 `bash` 呼叫之前執行已安裝的 `syag hook-guard`。圖譜新鮮/陳舊的判斷以及 `SYAG_HOOK_STRICT=1` 的每工作階段一次的已索引讀取拒絕都來自同一套策略，因此 Pi 與 Claude Code 的掛鉤行為一致；指引以 `<system-reminder source="syag">` 導引訊息的形式到達。它需要 Pi 0.58.4 或更新版本：更早的版本會讓一條導引訊息跳過平行工具呼叫批次的其餘部分。該套件隨 Syag 安裝一起發布，所以請持久化安裝 Syag（`uv tool install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` 或 `pipx install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"`，而不是 `uvx`），在安裝或升級後重新啟動 Pi，並用 `syag pi guard uninstall` 移除它。只有本地檔案目標會被檢查；該掛鉤需要 `syag` 位於專案之外的一個絕對 `PATH` 條目上，受限於兩秒、256 KiB 輸入/64 KiB 輸出的呼叫，並且在出錯時放行。同一個套件也會在 [Oh My Pi](https://github.com/can1357/oh-my-pi) 中載入：`omp plugin install "$(syag pi guard path)"`。註冊的路徑包含 Python 版本和 venv，所以在更改任一者之後請重新執行 `syag pi guard install`，並用 `pi remove <old path>` 移除舊條目。

> Codex 使用 `$syag` 而不是 `/syag`。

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

## 讓你的助理始終使用圖譜

在建立完圖譜之後，在你的專案裡執行一次：

在你的專案裡執行一次 `syag <platform> install`，例如 `syag claude install` 或 `syag codex install`（或 `syag install --platform <name>`）。

這會寫入一個小的設定檔，告訴你的助理在遇到程式碼庫問題時去查詢知識圖譜，優先使用像 `syag query "<question>"` 這樣有範圍的查詢，而不是讀取完整報告或 grep 原始檔案。

- **掛鉤平台**（Claude Code、Gemini CLI）：掛鉤會在搜尋類工具呼叫之前（並且在 Claude Code 上，在透過 Read/Glob 工具逐個讀取原始檔案之前）自動觸發，把你的助理引向圖譜路徑。
- **指令檔平台**（Codex、OpenCode、Cursor 等）：持久的指令檔（`AGENTS.md`、`.cursor/rules/` 等）提供同樣的查詢優先指引。

`GRAPH_REPORT.md` 仍然可用於廣泛的架構審查。

每個平台具體寫入哪些檔案（CodeBuddy 的 `CODEBUDDY.md` + `PreToolUse` 掛鉤、Codex 的 `AGENTS.md`、Kilo 的原生 `.kilo` 外掛、Cursor 的 `alwaysApply` 規則等等）在 **[Always-on setup](../USER_GUIDE.md)** 中有介紹。

要一次性從所有平台移除 syag：`syag uninstall`（加 `--purge` 還會刪除 `syag-out/`）。或者使用各平台的命令（例如 `syag claude uninstall`）。

### 用 CLI 技能還是 MCP 指示？

`syag install` 安裝的指令，和隨 Syag MCP 連接一起提供的指令，描述的是查詢圖譜的不同方式：

| 設定 | 使用哪套指引 | 查詢存取 |
|---|---|---|
| 本地 CLI 和已安裝的助理技能 | 由 `syag install` 寫入的平台指令 | 針對本地圖譜（預設 `syag-out/`）執行 `syag query`、`syag path` 和 `syag explain`。 |
| 已連接的 Syag MCP 伺服器 | 該連接的指令以及該伺服器列出的工具 | 針對該連接所服務的圖譜呼叫所列的 MCP 工具。工具名稱和描述來自伺服器。 |

兩者都鼓勵在廣泛的原始碼搜尋之前先進行有範圍的圖譜查詢。選擇與你助理實際能存取的工具相符的那套指令；兩個程式碼區塊都沒有為你助理的指令檔確立一條普遍的優先規則。如果你同時使用兩種整合，弄清每種查詢的是哪張圖，並選擇一條主要的查詢路徑，而不是把兩個無條件的指令區塊都複製進 `AGENTS.md`。

`syag install` 安裝的是本地助理整合；它不會建立 MCP 連接。一個 MCP 用戶端不需要執行本地 CLI 查詢才能使用其連接的伺服器。一個本地託管的伺服器仍然需要它自己的 Syag 安裝和圖譜，而一個託管連接可能服務的是一張不在用戶端工作目錄中的圖譜。如果預期的工具缺失，請檢查相關的 CLI 安裝或 MCP 連接，而不是把另一種設定的指令當作可以互換的。

---

## 透過 MCP 連接你的代理

Install the local MCP extra from the official source. Configure the client with the absolute path to the installed `syag-mcp` executable and `--graph /absolute/project/syag-out/graph.json`. No hosted account is required. For OpenCode 2.x, see the [release notes](https://github.com/TheHalfMoon/Syag/releases/tag/v0.1.0) and the local guide.

| 工具 | 它的作用 |
|---|---|
| `query_graph` | 用自然語言問一個問題，取回相關的子圖 |
| `shortest_path` | 追蹤兩個節點如何相連 |
| `get_node` / `get_neighbors` | 查找一個節點以及它所接觸的內容 |
| `get_community` / `god_nodes` | 偵測到的社群，以及連接最多的樞紐 |
| `get_section` | 讀取圖譜中一個帶標籤的區域 |
| `graph_stats` | 圖譜的規模、語言以及邊的細分 |

該伺服器還公開了 PR 工具（`list_prs`、`get_pr_impact`、`triage_prs`），讓你的代理能夠在帶有圖譜脈絡的情況下審查拉取請求。

---

## 報告裡有什麼

`GRAPH_REPORT.md` 彙總了連接最多的元件、子系統和關鍵路徑，供廣泛的架構審查。圖譜是如何建立的以及它包含什麼：**[How syag works](../USER_GUIDE.md)**。

---

## 它能處理哪些檔案：~40 languages

syag 以 tree-sitter AST 在本地解析 ~40 programming languages，並透過一次可選的語意處理映射文件、PDF、圖片和音訊/影片。完整列表：**[Supported inputs](../USER_GUIDE.md)**。

---

## 常用指令

```bash
/syag .                        # build graph for current folder
/syag ./docs --update          # re-extract only changed files
/syag . --cluster-only         # rerun clustering without re-extracting
/syag . --cluster-only --resolution 1.5      # 更細粒度的子系統
/syag . --cluster-only --exclude-hubs 99     # 從連接最多的元件排名中抑制工具類超級樞紐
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
syag prs --conflicts           # 共享圖譜子系統的 PR：合併順序風險
```

見下方的[完整命令參考](#full-command-reference)。

---

## 忽略檔案

syag 遵守 `.gitignore`，並支援 `--exclude` 模式和專案級的 `.syagignore`。詳情：**[Configuration](../USER_GUIDE.md)**。

## 專案設定

在掃描根目錄建立一個 `.syagrc`，用於存放屬於專案而不是某一次執行的設定。每行一個 `key=value`；以 `#` 開頭的行是註解。

**有歧義的副檔名。** 有些副檔名在不同專案裡代表不同的語言：`.inc` 在 pfSense 上是 PHP，在 Delphi 工程裡是 Pascal，在別處是 SQL 或組合語言；`.h` 是 C 或 C++；`.m` 是 Objective-C 或 MATLAB。syag 必須選一個全域預設值，而當它選錯時，檔案並不會失敗：它會按錯誤的語言解析，產出少量無關緊要的節點，於是圖譜看起來是有內容的，而真正的符號卻缺失了。請宣告該副檔名在你的儲存庫裡是什麼：

```
# .syagrc
# A language name:
language.inc=php
# Or an extension syag already knows:
language.tpl=.ts
# Baked into the git hooks (see Team setup):
viz_node_limit=0
```

該宣告會貫穿分類、提取器選擇、語法和解析、匯入、`syag watch` 以及 AST 快取（一個在不同語言下重新解析的檔案永遠不會重用舊條目），並且同一個 `.syagrc` 會被 `extract`、`update`、掛鉤、MCP 伺服器以及 `/syag` 技能讀取。輸入錯誤會在 stderr 上報告一次，然後掃描會用預設值繼續。宣告如何與快取、增量重建和匯入解析互動：**[Configuration](../USER_GUIDE.md)**。

---

## 團隊設定

提交或分享圖譜，讓你的整個團隊查詢相同的脈絡，並用圖譜脈絡審查拉取請求。見 **[Share context with your team](../USER_GUIDE.md)** 和 **[Review pull requests](../USER_GUIDE.md)**。

---

## 直接使用圖譜

除了你的 AI 助理，你還可以用 `syag query`、`syag path` 和 `syag explain` 直接從 CLI 查詢 `graph.json`。一個符合多個節點的名稱會被拒絕，並列出候選項，而不是去猜。指令稿可以從結束代碼讀取結果：`0` 是有答案，`3` 是名稱有歧義，`4` 是沒有符合的節點。見 **[Ask better graph questions](../USER_GUIDE.md)** 和 **[query reference](../USER_GUIDE.md)**。

---

## 環境變數

後端、API key、掛鉤行為和調校都由環境變數控制。完整表格：**[Configuration](../USER_GUIDE.md)**。

---

## 隱私

- **程式碼檔案**：透過 tree-sitter 在本地處理。沒有任何內容離開你的機器。一個純程式碼語料庫不需要 API key：`syag extract` 完全離線執行。在混合儲存庫上，加 `--code-only` 只索引程式碼，跳過那些本來需要 LLM 的文件/PDF/圖片。
- **影片/音訊**：以 faster-whisper 在本地轉錄。沒有任何內容離開你的機器。
- **文件、PDF、圖片**：傳送給你的 AI 助理做語意提取（透過 `/syag` 技能，使用你 IDE 工作階段執行的任何模型）。無頭的 `syag extract` 需要 `GEMINI_API_KEY` / `GOOGLE_API_KEY`（Gemini）、`MOONSHOT_API_KEY`（Kimi）、`ANTHROPIC_API_KEY`（Claude）、`OPENAI_API_KEY`（OpenAI）、`DEEPSEEK_API_KEY`（DeepSeek）、一個執行中的 Ollama 實例（`OLLAMA_BASE_URL`）、透過標準提供者鏈的 AWS 憑證（Bedrock, 無需 API key，使用 IAM），或 `claude` CLI 二進位檔（Claude Code, 無需 API key，使用你的 Claude 訂閱）。`--dedup-llm` 旗標使用同一個 key。
- **資料駐留**：`syag extract` 會根據設定了哪個 API key 自動偵測使用哪個提供者（優先順序：Gemini → Kimi → Claude → OpenAI → DeepSeek → Azure → Bedrock → Ollama）。對於有資料駐留要求的程式碼，使用 `--backend ollama`（完全本地）或傳入一個明確的 `--backend` 旗標。Kimi（`MOONSHOT_API_KEY`）會路由到位於中國的 Moonshot AI 伺服器。
- **無遙測**，無使用情況追蹤，無分析。
- **查詢記錄**：每一次 `syag query`、`syag path`、`syag explain` 以及 MCP `query_graph` 呼叫都會以 JSON Lines 格式記錄到 `~/.cache/syag-queries.log`（時間戳、問題、語料庫、回傳的節點、耗時）。完整的子圖回應預設**不**儲存。設定 `SYAG_QUERY_LOG_DISABLE=1` 以退出，或設定 `SYAG_QUERY_LOG=/dev/null` 以在不停用程式碼路徑的情況下靜默。

---

## 疑難排解

常見的安裝和提取問題及其修復：**[Troubleshooting](../USER_GUIDE.md)**。

---

## 完整指令參考

每個命令和旗標，附範例：**[CLI reference](../USER_GUIDE.md)**。

---

## Reference additions

See [the full technical reference](../REFERENCE.md) for additional labeling limits, query configuration, the latest CLI options and examples. Hosted features are outside the local release. The original translated technical material is adapted from the licensed donor; native-language review is pending. The bare install command defaults to Claude Code; select your platform explicitly. Set SYAG_BACKEND=none for deterministic code-only use, because a backend can be auto-detected. Prefer the local guide for the current tested workflow.
