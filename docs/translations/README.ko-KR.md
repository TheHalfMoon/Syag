# Syag — 빠른 시작

Syag는 로컬 소스 코드와 문서를 개발자와 코딩 어시스턴트가 검색할 수 있는 지식 그래프로 변환합니다.

## 설치

Git과 uv를 설치하세요. 패키지는 아직 PyPI에 공개되지 않았으므로 공식 소스를 사용하세요.

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"
syag --help
~~~

## 로컬 분석

프로젝트 폴더에서 backend를 none으로 설정하세요. 코드 분석에는 모델이나 유료 API가 필요하지 않습니다.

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

## 검색 및 통합

함수 이름을 실제 프로젝트의 이름으로 바꾸고 필요한 통합만 선택하세요. 결과를 검증하세요.

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## 추가 정보

문서 분석에는 로컬 Ollama를 구성할 수 있습니다. 전체 가이드는 MCP, 내보내기, 업데이트, 개인정보 보호를 다룹니다. 웹사이트와 호스팅 서비스는 아직 포함되지 않습니다.

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)

---

## 무엇을 하는가

기본으로 제공되는 것은 다음과 같습니다:

| 기능 | 얻는 것 |
|---|---|
| **가장 많이 연결된 컴포넌트** | 모든 것이 거쳐 흐르는 개념 — 그래프의 허브(*god nodes* 라고도 함) |
| **서브시스템** | 그래프를 응집된 그룹으로 분할(Leiden *communities*)하고, 각각에 LLM 없는 라벨을 붙입니다 |
| **Cross-file links** | `calls` / `imports` / `inherits` / `mixes_in` 를 tree-sitter AST 를 통해 ~40 languages 에 걸쳐 해석합니다 |
| **Query, path, explain** | 질문하기, 두 대상 사이의 경로 추적하기, 하나의 개념 설명하기. 모두 `graph.json` 을 대상으로 합니다 |
| **Rationale + doc refs** | `# NOTE:` / `# WHY:` 주석과 ADR/RFC 인용이 일급 노드가 되어 코드에 연결됩니다 |
| **Beyond code** | 문서, PDF, 이미지, 동영상/오디오가 모두 같은 그래프에 매핑됩니다 |
| **Local-first** | 코드는 tree-sitter 로 로컬에서 파싱됩니다(LLM 없음, 무엇도 머신을 벗어나지 않음). 문서/미디어에 대한 의미 분석 패스만 백엔드를 호출하며, 그것도 당신이 설정한 경우에만 그렇습니다 |

---

## 언제 Syag 를 써야 하는가

코드베이스를 그냥 훑어 읽는 것이 아니라 이해해야 할 때 그래프를 사용하세요:

| 상황 | Syag 에게 물어볼 것 |
|---|---|
| 낯선 프로젝트에 합류할 때 | “주요 컴포넌트가 어떻게 연결되는지 설명해줘.” |
| 공유 컴포넌트를 변경할 때 | “그 호출자와 의존성을 추적해줘.” |
| 버그를 조사할 때 | “이 엔드포인트와 스토리지 사이의 경로를 보여줘.” |
| 이전 작업을 다시 볼 때 | “관련된 설계 결정과 메모를 찾아줘.” |

---

## 사전 요구 사항

| 요구 사항 | 최소 | 확인 | 설치 |
|---|---|---|---|
| Python | 3.11.5–3.14 | `python --version` | [python.org](https://www.python.org/downloads/) |
| uv *(recommended)* | any | `uv --version` | `curl -LsSf https://astral.sh/uv/install.sh \| sh` |
| pipx *(alternative)* | any | `pipx --version` | `pip install pipx` |

**macOS 빠른 설치(Homebrew):**
```bash
brew install python@3.12 uv
```

**Windows 빠른 설치:**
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

그런 다음 `syag install` 을 한 번 실행하세요. 어떤 어시스턴트를 쓰는지 감지하여 스킬을 등록하므로, 어시스턴트별 설정이 필요 없습니다. AI 어시스턴트를 열고 `/syag .` 를 입력하세요.

어시스턴트 스킬을 사용자 프로필이 아니라 현재 저장소에 설치하려면 `--project` 를 추가하세요:

```bash
syag install --project
syag install --project --platform codex
```

프로젝트 범위 설치는 현재 디렉터리 아래에 기록됩니다. 예를 들어 `.claude/skills/syag/SKILL.md` 또는 `.agents/skills/syag/SKILL.md`(그리고 스킬이 필요 시 로드하는 `references/` 사이드카)이며, 커밋할 수 있는 파일에 대해 `git add` 힌트를 출력합니다. 프로젝트 범위 설치를 지원하는 플랫폼별 명령도 같은 플래그를 받습니다. 예를 들어 `syag claude install --project` 또는 `syag codex install --project` 입니다.

> [!TIP]
> `command not found`, Mac/Windows 의 `pip` 문제, PowerShell 따옴표, `uvx` 사용법, git-hook 의 PATH 특이점, 또는 strict 모드에 부딪혔나요? **[Installation](../USER_GUIDE.md)** 과 **[Troubleshooting](../USER_GUIDE.md)** 을 참고하세요.

<details>
<summary><b>Pick your platform</b> (20+ assistants, click to expand)</summary>

| Platform | Install command |
|----------|----------------|
| Claude Code (Linux/Mac) | `syag install` |
| Claude Code (Windows) | `syag install` (auto-detected) or `syag install --platform windows` |
| CodeBuddy | `syag install --platform codebuddy` |
| Codex | `syag install --platform codex` (`$syag` 로 호출) |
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

Codex 사용자는 병렬 추출을 위해 `~/.codex/config.toml` 의 `[features]` 아래에 `multi_agent = true` 도 필요합니다. CodeBuddy 는 Claude Code 와 동일한 Agent tool 및 PreToolUse hook 메커니즘을 사용합니다. Factory Droid 는 병렬 서브에이전트 디스패치에 `Task` tool 을 사용합니다. OpenClaw 와 Aider 는 순차 추출을 사용합니다(이 플랫폼들에서 병렬 에이전트 지원은 아직 초기 단계입니다). Trae 는 병렬 서브에이전트 디스패치에 Agent tool 을 사용하며 `PreToolUse` hook 을 지원하지 **않으므로**, AGENTS.md 가 상시 작동 메커니즘이 됩니다.

`--platform agents`(별칭 `--platform skills`)는 범용 크로스 프레임워크 [Agent-Skills](https://github.com/anthropics/skills) 위치를 대상으로 합니다: 전역 설치에는 스펙의 사용자 전역 `~/.agents/skills/`(`npx skills` 와 스펙 준수 프레임워크가 읽음)를, 프로젝트(`--project`) 설치에는 `./.agents/skills/` 를 사용합니다. 맨 `syag install` 은 설계상 단일 플랫폼(Claude Code)으로 유지됩니다: `.agents/skills` 를 읽는 어떤 프레임워크에서도 스킬이 발견되기를 원한다면 이름이 지정된 `agents` 플랫폼을 사용하세요.

Pi 에는 `PreToolUse` hook 이 없으므로, `syag pi guard install` 은 (Pi 자체의 `pi install <package directory>` 를 통해) 네이티브 Pi 확장을 등록하여, Pi 의 `read`, `grep`, `find` 및 검색형 `bash` 호출 이전에 설치된 `syag hook-guard` 를 실행합니다. 신선/오래됨 그래프 판단과 `SYAG_HOOK_STRICT=1` 의 세션당 한 번 인덱스된 읽기 거부는 동일한 정책에서 나오므로, Pi 는 Claude Code 의 hook 동작과 일치합니다. 안내는 `<system-reminder source="syag">` 스티어링 메시지로 도착합니다. Pi 0.58.4 이상이 필요합니다: 그 이전 버전은 스티어링 메시지가 병렬 도구 호출 배치의 나머지를 건너뛰게 합니다. 이 패키지는 Syag 설치 안에 함께 들어 있으므로, Syag 를 영속적으로 설치하고(`uvx` 가 아니라 `uv tool install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` 또는 `pipx install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"`), 설치 또는 업그레이드 후 Pi 를 재시작하며, `syag pi guard uninstall` 로 제거하세요. 검사되는 것은 로컬 파일 대상뿐입니다. 이 hook 은 프로젝트 외부의 절대 `PATH` 항목에 `syag` 가 있어야 하고, 2 초, 입력 256 KiB/출력 64 KiB 호출로 제한되며, 실패 시 열린 상태로 통과시킵니다. 같은 패키지는 [Oh My Pi](https://github.com/can1357/oh-my-pi) 에도 로드됩니다: `omp plugin install "$(syag pi guard path)"`. 등록된 경로에는 Python 버전과 venv 가 포함되므로, 둘 중 하나를 변경한 뒤에는 `syag pi guard install` 을 다시 실행하고, 이전 항목은 `pi remove <old path>` 로 제거하세요.

> Codex 는 `/syag` 대신 `$syag` 를 사용합니다.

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

## 어시스턴트가 항상 그래프를 사용하게 만들기

그래프를 만든 뒤, 프로젝트에서 이것을 한 번 실행하세요:

프로젝트에서 `syag <platform> install` 을 한 번 실행하세요. 예를 들어 `syag claude install` 또는 `syag codex install`(또는 `syag install --platform <name>`)입니다.

이것은 작은 설정 파일을 기록하여, 코드베이스 질문에서는 지식 그래프를 참조하고, 전체 보고서를 읽거나 원시 파일을 grep 하는 것보다 `syag query "<question>"` 같은 범위가 한정된 쿼리를 선호하도록 어시스턴트에게 지시합니다.

- **Hook 플랫폼**(Claude Code, Gemini CLI): 검색형 도구 호출 이전에(그리고 Claude Code 에서는 Read/Glob 도구로 소스 파일을 하나씩 읽기 전에도) hook 이 자동으로 발동하여 어시스턴트를 그래프 경로로 유도합니다.
- **지침 파일 플랫폼**(Codex, OpenCode, Cursor 등): 영속적인 지침 파일(`AGENTS.md`, `.cursor/rules/` 등)이 동일한 쿼리 우선 안내를 제공합니다.

`GRAPH_REPORT.md` 는 폭넓은 아키텍처 검토에 여전히 사용할 수 있습니다.

각 플랫폼이 정확히 어떤 파일을 기록하는지(CodeBuddy 의 `CODEBUDDY.md` + `PreToolUse` hooks, Codex 의 `AGENTS.md`, Kilo 의 네이티브 `.kilo` 플러그인, Cursor 의 `alwaysApply` 규칙 등)는 **[Always-on setup](../USER_GUIDE.md)** 에서 다룹니다.

모든 플랫폼에서 syag 를 한 번에 제거하려면: `syag uninstall`(`--purge` 를 추가하면 `syag-out/` 도 삭제). 또는 플랫폼별 명령(예: `syag claude uninstall`)을 사용하세요.

### CLI 스킬인가 MCP 지시인가?

`syag install` 이 설치하는 지침과 Syag MCP 연결과 함께 제공되는 지침은 그래프를 쿼리하는 서로 다른 방식을 설명합니다:

| Setup | Guidance to use | Query access |
|---|---|---|
| 로컬 CLI 및 설치된 어시스턴트 스킬 | `syag install` 이 기록한 플랫폼 지침 | 로컬 그래프(기본값 `syag-out/`)를 대상으로 `syag query`, `syag path`, `syag explain` 을 실행합니다. |
| 연결된 Syag MCP 서버 | 해당 연결의 지침과 그 서버가 나열한 도구 | 해당 연결이 제공하는 그래프를 대상으로 나열된 MCP 도구를 호출합니다. 도구 이름과 설명은 서버에서 옵니다. |

둘 다 폭넓은 소스 검색 이전에 범위가 한정된 그래프 쿼리를 권장합니다. 어시스턴트가 실제로 접근할 수 있는 도구에 맞는 지침을 선택하세요. 어느 블록도 어시스턴트의 지침 파일에 대한 보편적 우선순위 규칙을 수립하지 않습니다. 두 통합을 모두 사용한다면, 각각이 어떤 그래프를 쿼리하는지 식별하고, 두 개의 무조건적 지침 블록을 `AGENTS.md` 에 복사하는 대신 하나의 주요 쿼리 경로를 선택하세요.

`syag install` 은 로컬 어시스턴트 통합을 설치하며, MCP 연결을 수립하지는 않습니다. MCP 클라이언트는 연결된 서버를 사용하기 위해 로컬 CLI 쿼리를 실행할 필요가 없습니다. 로컬에 호스팅된 서버는 여전히 자체 Syag 설치와 그래프가 필요하지만, 호스팅된 연결은 클라이언트의 작업 디렉터리에 존재하지 않는 그래프를 제공할 수 있습니다. 기대한 도구가 보이지 않으면, 다른 설정의 지침을 서로 바꿔 쓸 수 있는 것으로 취급하지 말고 해당 CLI 설치나 MCP 연결을 확인하세요.

---

## MCP 로 에이전트 연결하기

Install the local MCP extra from the official source. Configure the client with the absolute path to the installed `syag-mcp` executable and `--graph /absolute/project/syag-out/graph.json`. No hosted account is required. For OpenCode 2.x, see the [release notes](https://github.com/TheHalfMoon/Syag/releases/tag/v0.1.0) and the local guide.

| 도구 | 하는 일 |
|---|---|
| `query_graph` | 자연어로 질문하면, 관련된 서브그래프를 돌려받습니다 |
| `shortest_path` | 두 노드가 어떻게 연결되는지 추적합니다 |
| `get_node` / `get_neighbors` | 노드와 그것이 맞닿는 것을 조회합니다 |
| `get_community` / `god_nodes` | 검출된 커뮤니티와 가장 많이 연결된 허브 |
| `get_section` | 그래프의 라벨이 붙은 영역을 읽습니다 |
| `graph_stats` | 그래프의 규모, 언어, 엣지 분포 |

서버는 PR 도구(`list_prs`, `get_pr_impact`, `triage_prs`)도 노출하므로, 에이전트가 그래프 컨텍스트로 풀 리퀘스트를 검토할 수 있습니다.

---

## 보고서에 담긴 내용

`GRAPH_REPORT.md` 는 폭넓은 아키텍처 검토를 위해 가장 많이 연결된 컴포넌트, 서브시스템, 핵심 경로를 요약합니다. 그래프가 어떻게 구축되고 무엇을 담고 있는지는 **[How syag works](../USER_GUIDE.md)** 를 참고하세요.

---

## 처리하는 파일: ~40 languages

syag 는 ~40 programming languages 를 tree-sitter AST 로 로컬에서 파싱하고, 선택적 의미 분석 패스를 통해 문서, PDF, 이미지, 오디오/동영상을 매핑합니다. 전체 목록: **[Supported inputs](../USER_GUIDE.md)**.

---

## 자주 쓰는 명령어

```bash
/syag .                        # build graph for current folder
/syag ./docs --update          # re-extract only changed files
/syag . --cluster-only         # rerun clustering without re-extracting
/syag . --cluster-only --resolution 1.5      # 더 세분화된 서브시스템
/syag . --cluster-only --exclude-hubs 99     # 가장 많이 연결된 컴포넌트 순위에서 유틸리티 슈퍼허브를 억제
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
syag prs --conflicts           # 그래프 서브시스템을 공유하는 PR: 병합 순서 위험
```

아래의 [전체 명령 레퍼런스](#full-command-reference)를 참고하세요.

---

## 파일 무시하기

syag 는 `.gitignore` 를 존중하고, `--exclude` 패턴과 프로젝트 `.syagignore` 를 지원합니다. 자세한 내용: **[Configuration](../USER_GUIDE.md)**.

## 프로젝트 구성

한 번의 실행이 아니라 프로젝트에 속하는 설정을 위해, 스캔 루트에 `.syagrc` 를 만드세요. 한 줄에 하나의 `key=value` 이고, `#` 로 시작하는 줄은 주석입니다.

**모호한 확장자.** 일부 확장자는 프로젝트에 따라 다른 언어를 의미합니다: `.inc` 는 pfSense 에서 PHP, Delphi 트리에서 Pascal, 그 밖에서는 SQL 또는 어셈블리입니다. `.h` 는 C 또는 C++, `.m` 은 Objective-C 또는 MATLAB 입니다. syag 는 하나의 전역 기본값을 골라야 하고, 잘못 고르더라도 파일이 실패하지는 않습니다: 잘못된 언어로 파싱되어 몇 개의 부수적인 노드를 만들어내므로, 실제 심볼은 빠져 있는데도 그래프는 채워져 있는 것처럼 보입니다. 해당 확장자가 당신의 레포에서 무엇을 의미하는지 선언하세요:

```
# .syagrc
# A language name:
language.inc=php
# Or an extension syag already knows:
language.tpl=.ts
# Baked into the git hooks (see Team setup):
viz_node_limit=0
```

이 선언은 분류, 추출기 선택, 문법과 해석, 임포트, `syag watch`, 그리고 AST 캐시(다른 언어로 다시 파싱된 파일은 이전 항목을 결코 재사용하지 않음)를 거쳐 흐르며, 같은 `.syagrc` 는 `extract`, `update`, hooks, MCP 서버, `/syag` 스킬에 의해 읽힙니다. 오타는 stderr 에 한 번 보고되고 스캔은 기본값으로 계속됩니다. 선언이 캐싱, 증분 재구축, 임포트 해석과 어떻게 상호 작용하는지는 **[Configuration](../USER_GUIDE.md)** 을 참고하세요.

---

## 팀 설정

그래프를 커밋하거나 공유하여 팀 전체가 같은 컨텍스트를 쿼리하게 하고, 그래프 컨텍스트로 풀 리퀘스트를 검토하세요. **[Share context with your team](../USER_GUIDE.md)** 와 **[Review pull requests](../USER_GUIDE.md)** 를 참고하세요.

---

## 그래프를 직접 사용하기

AI 어시스턴트 외에도, `syag query`, `syag path`, `syag explain` 로 CLI 에서 직접 `graph.json` 을 쿼리할 수 있습니다. 여러 노드에 일치하는 이름은 추측하지 않고 후보를 나열하며 거부됩니다. 스크립트는 종료 코드로 결과를 읽을 수 있습니다: `0` 은 답, `3` 은 모호한 이름, `4` 는 일치하는 노드 없음. **[Ask better graph questions](../USER_GUIDE.md)** 와 **[query reference](../USER_GUIDE.md)** 를 참고하세요.

---

## 환경 변수

백엔드, API key, hook 동작, 튜닝은 환경 변수로 제어됩니다. 전체 표: **[Configuration](../USER_GUIDE.md)**.

---

## 개인정보 보호

- **코드 파일**: tree-sitter 를 통해 로컬에서 처리됩니다. 무엇도 당신의 머신을 벗어나지 않습니다. 코드만 있는 코퍼스는 API key 가 필요 없습니다: `syag extract` 는 완전히 오프라인으로 실행됩니다. 혼합 레포에서는 `--code-only` 를 추가하면 코드만 인덱싱하고, 그렇지 않으면 LLM 이 필요했을 문서/PDF/이미지를 건너뜁니다.
- **동영상 / 오디오**: faster-whisper 로 로컬에서 전사됩니다. 무엇도 당신의 머신을 벗어나지 않습니다.
- **문서, PDF, 이미지**: 의미 추출을 위해 당신의 AI 어시스턴트로 전송됩니다(`/syag` 스킬을 통해, IDE 세션이 실행하는 모델을 사용). 헤드리스 `syag extract` 는 `GEMINI_API_KEY` / `GOOGLE_API_KEY`(Gemini), `MOONSHOT_API_KEY`(Kimi), `ANTHROPIC_API_KEY`(Claude), `OPENAI_API_KEY`(OpenAI), `DEEPSEEK_API_KEY`(DeepSeek), 실행 중인 Ollama 인스턴스(`OLLAMA_BASE_URL`), 표준 제공자 체인을 통한 AWS 자격 증명(Bedrock, API key 불필요, IAM 사용), 또는 `claude` CLI 바이너리(Claude Code, API key 불필요, 당신의 Claude 구독 사용)가 필요합니다. `--dedup-llm` 플래그는 같은 key 를 사용합니다.
- **데이터 레지던시**: `syag extract` 는 어떤 API key 가 설정되어 있는지에 따라 사용할 제공자를 자동 감지합니다(우선순위: Gemini → Kimi → Claude → OpenAI → DeepSeek → Azure → Bedrock → Ollama). 데이터 레지던시 요구가 있는 코드에는 `--backend ollama`(완전 로컬)를 사용하거나 명시적인 `--backend` 플래그를 전달하세요. Kimi(`MOONSHOT_API_KEY`)는 중국에 있는 Moonshot AI 서버로 라우팅됩니다.
- **텔레메트리 없음**, 사용 추적 없음, 분석 없음.
- **쿼리 로깅**: 모든 `syag query`, `syag path`, `syag explain`, 그리고 MCP `query_graph` 호출은 JSON Lines 형식으로 `~/.cache/syag-queries.log` 에 기록됩니다(타임스탬프, 질문, 코퍼스, 반환된 노드, 소요 시간). 전체 서브그래프 응답은 기본적으로 저장되지 **않습니다**. 옵트아웃하려면 `SYAG_QUERY_LOG_DISABLE=1` 을 설정하고, 코드 경로를 비활성화하지 않고 조용히 하려면 `SYAG_QUERY_LOG=/dev/null` 을 설정하세요.

---

## 문제 해결

흔한 설치 및 추출 문제와 그 해결책: **[Troubleshooting](../USER_GUIDE.md)**.

---

## 전체 명령어 레퍼런스

모든 명령과 플래그, 예시 포함: **[CLI reference](../USER_GUIDE.md)**.

---

## Reference additions

See [the full technical reference](../REFERENCE.md) for additional labeling limits, query configuration, the latest CLI options and examples. Hosted features are outside the local release. The original translated technical material is adapted from the licensed donor; native-language review is pending. The bare install command defaults to Claude Code; select your platform explicitly. Set SYAG_BACKEND=none for deterministic code-only use, because a backend can be auto-detected. Prefer the local guide for the current tested workflow.
