# Syag — Bắt đầu nhanh

Syag chuyển mã nguồn và tài liệu cục bộ thành đồ thị tri thức có thể tìm kiếm cho nhà phát triển và trợ lý lập trình.

## Cài đặt

Cài Git và uv. Gói chưa được phát hành trên PyPI; hãy dùng nguồn chính thức.

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"
syag --help
~~~

## Phân tích cục bộ

Trong thư mục dự án, đặt backend thành none. Phân tích mã không cần mô hình hay API trả phí.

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

## Tìm kiếm và tích hợp

Thay tên hàm bằng tên trong dự án và chỉ chọn tích hợp cần thiết. Kiểm tra kết quả.

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## Thông tin thêm

Có thể cấu hình Ollama cục bộ cho tài liệu. Hướng dẫn đầy đủ bao gồm MCP, xuất dữ liệu, cập nhật và quyền riêng tư. Trang web và dịch vụ lưu trữ chưa được bao gồm.

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)

---

## Nó làm gì

Những gì bạn nhận được ngay từ đầu:

| Khả năng | Bạn nhận được gì |
|---|---|
| **Các thành phần được kết nối nhiều nhất** | Các khái niệm mà mọi thứ chảy qua — các hub của đồ thị (còn gọi là *god nodes*) |
| **Hệ thống con** | Đồ thị được chia thành các nhóm gắn kết (Leiden *communities*), mỗi nhóm có một nhãn không cần LLM |
| **Cross-file links** | `calls` / `imports` / `inherits` / `mixes_in` được giải quyết xuyên qua ~40 languages thông qua tree-sitter AST |
| **Query, path, explain** | Hỏi một câu hỏi, lần theo đường đi giữa hai thứ, hoặc giải thích một khái niệm, tất cả đều dựa trên `graph.json` |
| **Rationale + doc refs** | Các chú thích `# NOTE:` / `# WHY:` và trích dẫn ADR/RFC trở thành các nút hạng nhất được liên kết với code |
| **Beyond code** | Tài liệu, PDF, hình ảnh, và video/âm thanh đều ánh xạ vào cùng một đồ thị |
| **Local-first** | Code được phân tích cục bộ bằng tree-sitter (không LLM, không gì rời khỏi máy của bạn); chỉ lượt xử lý ngữ nghĩa trên tài liệu/media mới gọi tới backend, và chỉ khi bạn cấu hình một backend |

---

## Khi nào nên dùng Syag

Hãy dùng đồ thị khi bạn cần hiểu một mã nguồn, chứ không chỉ đọc lướt qua nó:

| Tình huống | Hỏi Syag điều gì |
|---|---|
| Tham gia một dự án xa lạ | “Giải thích cách các thành phần chính kết nối với nhau.” |
| Thay đổi một thành phần dùng chung | “Lần theo các nơi gọi nó và các phụ thuộc của nó.” |
| Điều tra một lỗi | “Hiển thị đường đi giữa endpoint này và nơi lưu trữ.” |
| Xem lại công việc trước đó | “Tìm các quyết định thiết kế và ghi chú liên quan.” |

---

## Điều kiện tiên quyết

| Yêu cầu | Tối thiểu | Kiểm tra | Cài đặt |
|---|---|---|---|
| Python | 3.11.5–3.14 | `python --version` | [python.org](https://www.python.org/downloads/) |
| uv *(recommended)* | any | `uv --version` | `curl -LsSf https://astral.sh/uv/install.sh \| sh` |
| pipx *(alternative)* | any | `pipx --version` | `pip install pipx` |

**Cài đặt nhanh trên macOS (Homebrew):**
```bash
brew install python@3.12 uv
```

**Cài đặt nhanh trên Windows:**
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

Sau đó chạy `syag install` một lần. Nó phát hiện bạn chạy trợ lý nào và đăng ký kỹ năng, nên không cần thiết lập riêng cho từng trợ lý. Mở trợ lý AI của bạn và gõ `/syag .`

Để cài kỹ năng trợ lý vào kho hiện tại thay vì hồ sơ người dùng của bạn, thêm `--project`:

```bash
syag install --project
syag install --project --platform codex
```

Cài đặt theo phạm vi dự án ghi vào bên dưới thư mục hiện tại, ví dụ `.claude/skills/syag/SKILL.md` hoặc `.agents/skills/syag/SKILL.md` (cùng một sidecar `references/` mà kỹ năng tải khi cần), và in một gợi ý `git add` cho các tệp có thể commit. Các lệnh theo từng nền tảng hỗ trợ cài đặt theo phạm vi dự án chấp nhận cùng cờ đó, ví dụ `syag claude install --project` hoặc `syag codex install --project`.

> [!TIP]
> Gặp `command not found`, một vấn đề `pip` trên Mac/Windows, việc đặt dấu nháy trong PowerShell, cách dùng `uvx`, các đặc tính PATH của git-hook, hay chế độ strict? Xem **[Installation](../USER_GUIDE.md)** và **[Troubleshooting](../USER_GUIDE.md)**.

<details>
<summary><b>Pick your platform</b> (20+ assistants, click to expand)</summary>

| Platform | Install command |
|----------|----------------|
| Claude Code (Linux/Mac) | `syag install` |
| Claude Code (Windows) | `syag install` (auto-detected) or `syag install --platform windows` |
| CodeBuddy | `syag install --platform codebuddy` |
| Codex | `syag install --platform codex` (gọi bằng `$syag`) |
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

Người dùng Codex cũng cần `multi_agent = true` dưới `[features]` trong `~/.codex/config.toml` để trích xuất song song. CodeBuddy dùng cùng cơ chế Agent tool và PreToolUse hook như Claude Code. Factory Droid dùng `Task` tool để điều phối sub-agent song song. OpenClaw và Aider dùng trích xuất tuần tự (hỗ trợ agent song song vẫn còn ở giai đoạn đầu trên các nền tảng đó). Trae dùng Agent tool để điều phối sub-agent song song và **không** hỗ trợ `PreToolUse` hook, nên AGENTS.md là cơ chế luôn bật.

`--platform agents` (bí danh `--platform skills`) nhắm tới các vị trí [Agent-Skills](https://github.com/anthropics/skills) chung, liên khung: `~/.agents/skills/` theo đặc tả ở mức toàn người dùng (được đọc bởi `npx skills` và các khung tuân thủ đặc tả) cho cài đặt toàn cục, và `./.agents/skills/` cho cài đặt dự án (`--project`). Lệnh `syag install` trần vẫn là đơn nền tảng (Claude Code) theo thiết kế: dùng nền tảng có tên `agents` khi bạn muốn kỹ năng có thể được phát hiện bởi bất kỳ khung nào đọc `.agents/skills`.

Pi không có `PreToolUse` hook, nên `syag pi guard install` đăng ký một tiện ích mở rộng Pi gốc (thông qua `pi install <package directory>` của chính Pi) chạy `syag hook-guard` đã cài trước các lệnh `read`, `grep`, `find` và các lệnh `bash` kiểu tìm kiếm của Pi. Các quyết định đồ thị mới/cũ và việc từ chối đọc đã lập chỉ mục một lần mỗi phiên với `SYAG_HOOK_STRICT=1` đến từ cùng một chính sách, nên Pi khớp với hành vi hook của Claude Code; hướng dẫn đến dưới dạng một tin nhắn định hướng `<system-reminder source="syag">`. Nó cần Pi 0.58.4 trở lên: các phiên bản trước để một tin nhắn định hướng bỏ qua phần còn lại của một lô gọi công cụ song song. Gói này đi kèm bên trong bản cài đặt Syag, nên hãy cài Syag một cách bền vững (`uv tool install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` hoặc `pipx install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"`, không phải `uvx`), khởi động lại Pi sau khi cài hoặc nâng cấp, và gỡ bằng `syag pi guard uninstall`. Chỉ các mục tiêu tệp cục bộ được kiểm tra; hook cần `syag` nằm trên một mục `PATH` tuyệt đối bên ngoài dự án, bị giới hạn ở lệnh gọi hai giây, 256 KiB vào/64 KiB ra, và fail open. Cùng gói đó cũng tải trong [Oh My Pi](https://github.com/can1357/oh-my-pi): `omp plugin install "$(syag pi guard path)"`. Đường dẫn được đăng ký chứa phiên bản Python và venv, nên hãy chạy lại `syag pi guard install` sau khi thay đổi một trong hai, và gỡ mục cũ bằng `pi remove <old path>`.

> Codex dùng `$syag` thay vì `/syag`.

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

## Khiến trợ lý của bạn luôn dùng đồ thị

Chạy cái này một lần trong dự án của bạn sau khi dựng một đồ thị:

Chạy `syag <platform> install` một lần trong dự án của bạn, ví dụ `syag claude install` hoặc `syag codex install` (hoặc `syag install --platform <name>`).

Việc này ghi một tệp cấu hình nhỏ bảo trợ lý của bạn tham khảo đồ thị tri thức cho các câu hỏi về mã nguồn, ưu tiên các truy vấn giới hạn phạm vi như `syag query "<question>"` hơn là đọc toàn bộ báo cáo hoặc grep các tệp thô.

- **Nền tảng kiểu Hook** (Claude Code, Gemini CLI): một hook kích hoạt tự động trước các lệnh gọi công cụ kiểu tìm kiếm (và, trên Claude Code, trước khi đọc từng tệp nguồn một qua các công cụ Read/Glob) và đẩy trợ lý của bạn về phía đường đi đồ thị.
- **Nền tảng kiểu tệp hướng dẫn** (Codex, OpenCode, Cursor, v.v.): các tệp hướng dẫn bền vững (`AGENTS.md`, `.cursor/rules/`, v.v.) cung cấp cùng hướng dẫn ưu tiên truy vấn.

`GRAPH_REPORT.md` vẫn có sẵn cho việc rà soát kiến trúc trên diện rộng.

Chính xác tệp nào mỗi nền tảng ghi ra (`CODEBUDDY.md` + `PreToolUse` hooks của CodeBuddy, `AGENTS.md` của Codex, plugin `.kilo` gốc của Kilo, quy tắc `alwaysApply` của Cursor, v.v.) được đề cập trong **[Always-on setup](../USER_GUIDE.md)**.

Để gỡ syag khỏi mọi nền tảng cùng lúc: `syag uninstall` (thêm `--purge` để cũng xóa `syag-out/`). Hoặc dùng lệnh theo từng nền tảng (ví dụ `syag claude uninstall`).

### Skill CLI hay hướng dẫn MCP?

Các hướng dẫn được cài bởi `syag install` và các hướng dẫn đi kèm với một kết nối Syag MCP mô tả những cách khác nhau để truy vấn một đồ thị:

| Setup | Guidance to use | Query access |
|---|---|---|
| CLI cục bộ và kỹ năng trợ lý đã cài | Các hướng dẫn nền tảng được `syag install` ghi ra | Chạy `syag query`, `syag path`, và `syag explain` trên đồ thị cục bộ (`syag-out/` theo mặc định). |
| Máy chủ Syag MCP đã kết nối | Các hướng dẫn của kết nối đó và các công cụ mà máy chủ đó liệt kê | Gọi các công cụ MCP được liệt kê trên đồ thị mà kết nối đó phục vụ. Tên và mô tả công cụ đến từ máy chủ. |

Cả hai đều khuyến khích các truy vấn đồ thị giới hạn phạm vi trước các tìm kiếm nguồn trên diện rộng. Hãy chọn các hướng dẫn khớp với các công cụ mà trợ lý của bạn thực sự có thể truy cập; không khối nào thiết lập một quy tắc ưu tiên phổ quát cho các tệp hướng dẫn của trợ lý của bạn. Nếu bạn dùng cả hai tích hợp, hãy xác định mỗi cái truy vấn đồ thị nào và chọn một đường truy vấn chính thay vì sao chép hai khối hướng dẫn vô điều kiện vào `AGENTS.md`.

`syag install` cài đặt tích hợp trợ lý cục bộ; nó không thiết lập một kết nối MCP. Một client MCP không cần chạy các truy vấn CLI cục bộ để dùng máy chủ đã kết nối của nó. Một máy chủ được host cục bộ vẫn cần bản cài đặt Syag và đồ thị của riêng nó, trong khi một kết nối được host có thể phục vụ một đồ thị không hiện diện trong thư mục làm việc của client. Nếu các công cụ mong đợi bị thiếu, hãy kiểm tra bản cài đặt CLI hoặc kết nối MCP liên quan thay vì coi các hướng dẫn của thiết lập kia là có thể thay thế cho nhau.

---

## Kết nối agent của bạn qua MCP

Install the local MCP extra from the official source. Configure the client with the absolute path to the installed `syag-mcp` executable and `--graph /absolute/project/syag-out/graph.json`. No hosted account is required. For OpenCode 2.x, see the [release notes](https://github.com/TheHalfMoon/Syag/releases/tag/v0.1.0) and the local guide.

| Công cụ | Nó làm gì |
|---|---|
| `query_graph` | Hỏi một câu hỏi bằng ngôn ngữ tự nhiên, nhận lại đồ thị con liên quan |
| `shortest_path` | Lần theo cách hai nút kết nối với nhau |
| `get_node` / `get_neighbors` | Tra cứu một nút và những gì nó chạm tới |
| `get_community` / `god_nodes` | Các cộng đồng được phát hiện và các hub được kết nối nhiều nhất |
| `get_section` | Đọc một vùng có nhãn của đồ thị |
| `graph_stats` | Kích thước, ngôn ngữ, và phân tích cạnh của đồ thị |

Máy chủ cũng cung cấp bộ công cụ PR (`list_prs`, `get_pr_impact`, `triage_prs`) để agent của bạn có thể rà soát các pull request với ngữ cảnh đồ thị.

---

## Có gì trong báo cáo

`GRAPH_REPORT.md` tóm tắt các thành phần được kết nối nhiều nhất, các hệ thống con, và các đường đi chính cho việc rà soát kiến trúc trên diện rộng. Cách đồ thị được dựng và nó chứa gì: **[How syag works](../USER_GUIDE.md)**.

---

## Nó xử lý những tệp nào: ~40 languages

syag phân tích ~40 programming languages một cách cục bộ bằng tree-sitter AST, và ánh xạ tài liệu, PDF, hình ảnh, và âm thanh/video qua một lượt xử lý ngữ nghĩa tùy chọn. Danh sách đầy đủ: **[Supported inputs](../USER_GUIDE.md)**.

---

## Các lệnh thường dùng

```bash
/syag .                        # build graph for current folder
/syag ./docs --update          # re-extract only changed files
/syag . --cluster-only         # rerun clustering without re-extracting
/syag . --cluster-only --resolution 1.5      # các hệ thống con chi tiết hơn
/syag . --cluster-only --exclude-hubs 99     # loại bỏ các super-hub tiện ích khỏi xếp hạng thành phần được kết nối nhiều nhất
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
syag prs --conflicts           # các PR dùng chung hệ thống con của đồ thị: rủi ro thứ tự merge
```

Xem [tham khảo lệnh đầy đủ](#full-command-reference) bên dưới.

---

## Bỏ qua tệp

syag tôn trọng `.gitignore` và hỗ trợ các mẫu `--exclude` cùng một `.syagignore` cấp dự án. Chi tiết: **[Configuration](../USER_GUIDE.md)**.

## Cấu hình dự án

Tạo một `.syagrc` ở gốc quét cho các thiết lập thuộc về dự án chứ không thuộc về một lần chạy. Mỗi dòng một `key=value`; các dòng bắt đầu bằng `#` là chú thích.

**Các phần mở rộng mơ hồ.** Một số phần mở rộng mang ý nghĩa ngôn ngữ khác nhau trong các dự án khác nhau: `.inc` là PHP trên pfSense, là Pascal trong một cây Delphi, là SQL hoặc assembly ở nơi khác; `.h` là C hoặc C++; `.m` là Objective-C hoặc MATLAB. syag phải chọn một mặc định toàn cục, và khi nó chọn sai thì tệp không thất bại: nó được phân tích dưới dạng ngôn ngữ sai và tạo ra một nhúm nút ngẫu nhiên, nên đồ thị trông như có dữ liệu trong khi các ký hiệu thực lại bị thiếu. Hãy khai báo phần mở rộng đó có nghĩa gì trong repo của bạn:

```
# .syagrc
# A language name:
language.inc=php
# Or an extension syag already knows:
language.tpl=.ts
# Baked into the git hooks (see Team setup):
viz_node_limit=0
```

Khai báo này chảy qua phân loại, chọn trình trích xuất, ngữ pháp và giải quyết, import, `syag watch`, và bộ nhớ đệm AST (một tệp được phân tích lại dưới một ngôn ngữ khác sẽ không bao giờ tái dùng mục cũ), và cùng một `.syagrc` được đọc bởi `extract`, `update`, các hook, máy chủ MCP, và kỹ năng `/syag`. Một lỗi gõ được báo một lần trên stderr và việc quét tiếp tục với các mặc định. Cách các khai báo tương tác với bộ nhớ đệm, dựng lại tăng dần, và giải quyết import: **[Configuration](../USER_GUIDE.md)**.

---

## Thiết lập nhóm

Commit hoặc chia sẻ đồ thị để cả nhóm của bạn truy vấn cùng một ngữ cảnh, và rà soát các pull request với ngữ cảnh đồ thị. Xem **[Share context with your team](../USER_GUIDE.md)** và **[Review pull requests](../USER_GUIDE.md)**.

---

## Dùng đồ thị trực tiếp

Ngoài trợ lý AI của bạn, hãy truy vấn `graph.json` trực tiếp từ CLI với `syag query`, `syag path`, và `syag explain`. Một tên khớp với nhiều nút sẽ bị từ chối với các ứng viên được liệt kê thay vì đoán. Các script có thể đọc kết quả từ mã thoát: `0` một câu trả lời, `3` một tên mơ hồ, `4` không có nút khớp. Xem **[Ask better graph questions](../USER_GUIDE.md)** và **[query reference](../USER_GUIDE.md)**.

---

## Biến môi trường

Các backend, API key, hành vi hook, và tinh chỉnh được điều khiển bởi các biến môi trường. Bảng đầy đủ: **[Configuration](../USER_GUIDE.md)**.

---

## Quyền riêng tư

- **Tệp code**: được xử lý cục bộ qua tree-sitter. Không gì rời khỏi máy của bạn. Một kho chỉ có code không cần API key: `syag extract` chạy hoàn toàn ngoại tuyến. Trên một repo hỗn hợp, thêm `--code-only` để chỉ lập chỉ mục code và bỏ qua các tài liệu/PDF/hình ảnh mà lẽ ra sẽ cần một LLM.
- **Video / âm thanh**: được chép lời cục bộ với faster-whisper. Không gì rời khỏi máy của bạn.
- **Tài liệu, PDF, hình ảnh**: được gửi tới trợ lý AI của bạn để trích xuất ngữ nghĩa (qua kỹ năng `/syag`, dùng bất kỳ mô hình nào phiên IDE của bạn đang chạy). `syag extract` không giao diện cần `GEMINI_API_KEY` / `GOOGLE_API_KEY` (Gemini), `MOONSHOT_API_KEY` (Kimi), `ANTHROPIC_API_KEY` (Claude), `OPENAI_API_KEY` (OpenAI), `DEEPSEEK_API_KEY` (DeepSeek), một instance Ollama đang chạy (`OLLAMA_BASE_URL`), thông tin xác thực AWS qua chuỗi provider chuẩn (Bedrock - không cần API key, dùng IAM), hoặc tệp nhị phân CLI `claude` (Claude Code - không cần API key, dùng gói đăng ký Claude của bạn). Cờ `--dedup-llm` dùng cùng key.
- **Lưu trú dữ liệu**: `syag extract` tự động phát hiện dùng provider nào dựa trên API key nào được đặt (ưu tiên: Gemini → Kimi → Claude → OpenAI → DeepSeek → Azure → Bedrock → Ollama). Với code có yêu cầu lưu trú dữ liệu, dùng `--backend ollama` (hoàn toàn cục bộ) hoặc truyền một cờ `--backend` rõ ràng. Kimi (`MOONSHOT_API_KEY`) định tuyến tới các máy chủ Moonshot AI ở Trung Quốc.
- **Không telemetry**, không theo dõi sử dụng, không phân tích.
- **Ghi log truy vấn**: mọi lệnh gọi `syag query`, `syag path`, `syag explain`, và MCP `query_graph` được ghi vào `~/.cache/syag-queries.log` ở định dạng JSON Lines (dấu thời gian, câu hỏi, kho, các nút trả về, thời lượng). Các phản hồi đồ thị con đầy đủ theo mặc định **không** được lưu. Đặt `SYAG_QUERY_LOG_DISABLE=1` để từ chối, hoặc `SYAG_QUERY_LOG=/dev/null` để làm im lặng mà không vô hiệu hóa đường code.

---

## Khắc phục sự cố

Các vấn đề cài đặt và trích xuất thường gặp cùng cách khắc phục: **[Troubleshooting](../USER_GUIDE.md)**.

---

## Tham khảo lệnh đầy đủ

Mọi lệnh và cờ, kèm ví dụ: **[CLI reference](../USER_GUIDE.md)**.

---

## Reference additions

See [the full technical reference](../REFERENCE.md) for additional labeling limits, query configuration, the latest CLI options and examples. Hosted features are outside the local release. The original translated technical material is adapted from the licensed donor; native-language review is pending. The bare install command defaults to Claude Code; select your platform explicitly. Set SYAG_BACKEND=none for deterministic code-only use, because a backend can be auto-detected. Prefer the local guide for the current tested workflow.
