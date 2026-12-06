# Syag — เริ่มต้นใช้งานอย่างรวดเร็ว

Syag แปลงซอร์สโค้ดและเอกสารในเครื่องเป็นกราฟความรู้ที่ค้นหาได้สำหรับนักพัฒนาและผู้ช่วยเขียนโปรแกรม

## การติดตั้ง

ติดตั้ง Git และ uv แพ็กเกจยังไม่ได้เผยแพร่บน PyPI ให้ใช้แหล่งที่มาอย่างเป็นทางการ

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"
syag --help
~~~

## การวิเคราะห์ในเครื่อง

ตั้งค่า backend เป็น none ในโฟลเดอร์โปรเจกต์ การวิเคราะห์โค้ดจึงไม่ต้องใช้โมเดลหรือ API แบบเสียเงิน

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

## การค้นหาและการเชื่อมต่อ

แทนชื่อฟังก์ชันด้วยชื่อจริงในโปรเจกต์และเลือกเฉพาะการเชื่อมต่อที่ต้องการ ตรวจสอบผลลัพธ์

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## ข้อมูลเพิ่มเติม

สามารถตั้งค่า Ollama ในเครื่องสำหรับเอกสารได้ คู่มือฉบับเต็มครอบคลุม MCP การส่งออก การอัปเดต และความเป็นส่วนตัว เว็บไซต์และบริการโฮสต์ยังไม่รวมอยู่ในรุ่นนี้

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)

---

## มันทำอะไรได้บ้าง

สิ่งที่คุณได้ทันทีที่แกะกล่อง:

| ความสามารถ | สิ่งที่คุณได้รับ |
|---|---|
| **คอมโพเนนต์ที่เชื่อมต่อมากที่สุด** | แนวคิดที่ทุกอย่างไหลผ่าน — ฮับของกราฟ (หรือที่เรียกว่า *god nodes*) |
| **ระบบย่อย** | กราฟที่ถูกแบ่งออกเป็นกลุ่มที่เกาะเกี่ยวกัน (Leiden *ชุมชน*) แต่ละกลุ่มมีป้ายกำกับที่ไม่ต้องใช้ LLM |
| **Cross-file links** | `calls` / `imports` / `inherits` / `mixes_in` ตีความข้าม ~40 languages ผ่าน tree-sitter AST |
| **Query, path, explain** | ถามคำถามหนึ่งข้อ ตามเส้นทางระหว่างสองสิ่ง หรืออธิบายแนวคิดหนึ่งอย่าง ทั้งหมดกระทำกับ `graph.json` |
| **Rationale + doc refs** | คอมเมนต์ `# NOTE:` / `# WHY:` และการอ้างอิง ADR/RFC กลายเป็นโหนดชั้นหนึ่งที่เชื่อมโยงกับโค้ด |
| **Beyond code** | เอกสาร, PDF, รูปภาพ และวิดีโอ/เสียง ล้วนแมปเข้าสู่กราฟเดียวกัน |
| **Local-first** | โค้ดถูกแยกวิเคราะห์ในเครื่องด้วย tree-sitter (ไม่มี LLM ไม่มีอะไรออกจากเครื่องของคุณ) มีเพียงการประมวลผลเชิงความหมายกับเอกสาร/สื่อเท่านั้นที่เรียกใช้แบ็กเอนด์ และต่อเมื่อคุณกำหนดค่าไว้ |

---

## เมื่อใดควรหยิบ Syag มาใช้

หยิบกราฟมาใช้เมื่อคุณต้องการเข้าใจโค้ดเบส ไม่ใช่แค่อ่านผ่าน ๆ:

| สถานการณ์ | สิ่งที่ควรถาม Syag |
|---|---|
| เข้าร่วมโปรเจกต์ที่ไม่คุ้นเคย | "อธิบายว่าคอมโพเนนต์หลักเชื่อมต่อกันอย่างไร" |
| เปลี่ยนแปลงคอมโพเนนต์ที่ใช้ร่วมกัน | "ตามรอย callers และ dependencies ของมัน" |
| ตรวจสอบบั๊ก | "แสดงเส้นทางระหว่าง endpoint นี้กับ storage" |
| กลับไปทบทวนงานก่อนหน้า | "ค้นหา design decisions และโน้ตที่เกี่ยวข้อง" |

---

## ข้อกำหนดเบื้องต้น

| ข้อกำหนด | ขั้นต่ำ | ตรวจสอบ | ติดตั้ง |
|---|---|---|---|
| Python | 3.11.5–3.14 | `python --version` | [python.org](https://www.python.org/downloads/) |
| uv *(recommended)* | any | `uv --version` | `curl -LsSf https://astral.sh/uv/install.sh \| sh` |
| pipx *(alternative)* | any | `pipx --version` | `pip install pipx` |

**ติดตั้งด่วนบน macOS (Homebrew):**
```bash
brew install python@3.12 uv
```

**ติดตั้งด่วนบน Windows:**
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

จากนั้นรัน `syag install` หนึ่งครั้ง มันจะตรวจจับว่าคุณรันผู้ช่วยตัวใดและลงทะเบียนสกิลให้ จึงไม่มีการตั้งค่าแยกตามผู้ช่วยแต่ละตัว เปิดผู้ช่วย AI ของคุณแล้วพิมพ์ `/syag .`

หากต้องการติดตั้งสกิลของผู้ช่วยลงในที่เก็บปัจจุบันแทนโปรไฟล์ผู้ใช้ของคุณ ให้เพิ่ม `--project`:

```bash
syag install --project
syag install --project --platform codex
```

การติดตั้งแบบจำกัดขอบเขตโปรเจกต์จะเขียนไว้ใต้ไดเรกทอรีปัจจุบัน เช่น `.claude/skills/syag/SKILL.md` หรือ `.agents/skills/syag/SKILL.md` (พร้อมกับ `references/` sidecar ที่สกิลโหลดเมื่อจำเป็น) และพิมพ์คำแนะนำ `git add` สำหรับไฟล์ที่คอมมิตได้ คำสั่งเฉพาะแพลตฟอร์มที่รองรับการติดตั้งแบบจำกัดขอบเขตโปรเจกต์ก็รับแฟล็กเดียวกัน เช่น `syag claude install --project` หรือ `syag codex install --project`

> [!TIP]
> เจอ `command not found`, ปัญหา `pip` บน Mac/Windows, การใส่เครื่องหมายคำพูดใน PowerShell, การใช้ `uvx`, ความแปลกของ PATH ใน git-hook หรือโหมด strict อยู่ใช่ไหม? ดู **[Installation](../USER_GUIDE.md)** และ **[Troubleshooting](../USER_GUIDE.md)**

<details>
<summary><b>Pick your platform</b> (20+ assistants, click to expand)</summary>

| Platform | Install command |
|----------|----------------|
| Claude Code (Linux/Mac) | `syag install` |
| Claude Code (Windows) | `syag install` (auto-detected) or `syag install --platform windows` |
| CodeBuddy | `syag install --platform codebuddy` |
| Codex | `syag install --platform codex` (เรียกใช้ด้วย `$syag`) |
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

ผู้ใช้ Codex ต้องมี `multi_agent = true` ใต้ `[features]` ใน `~/.codex/config.toml` ด้วย เพื่อการสกัดแบบขนาน CodeBuddy ใช้กลไก Agent tool และ PreToolUse hook เดียวกับ Claude Code Factory Droid ใช้ `Task` tool สำหรับการจัดส่งซับเอเจนต์แบบขนาน OpenClaw และ Aider ใช้การสกัดแบบลำดับ (การรองรับเอเจนต์แบบขนานบนแพลตฟอร์มเหล่านั้นยังอยู่ช่วงต้น) Trae ใช้ Agent tool สำหรับการจัดส่งซับเอเจนต์แบบขนาน และ **ไม่** รองรับ `PreToolUse` hook ดังนั้น AGENTS.md จึงเป็นกลไกที่ทำงานตลอดเวลา

`--platform agents` (ชื่อพ้อง `--platform skills`) มุ่งไปที่ตำแหน่ง [Agent-Skills](https://github.com/anthropics/skills) แบบข้ามเฟรมเวิร์กทั่วไป: ใช้ `~/.agents/skills/` ซึ่งเป็นแบบ user-global ตามข้อกำหนด (อ่านโดย `npx skills` และเฟรมเวิร์กที่สอดคล้องกับข้อกำหนด) สำหรับการติดตั้งแบบ global และ `./.agents/skills/` สำหรับการติดตั้งแบบโปรเจกต์ (`--project`) คำสั่ง `syag install` เปล่า ๆ ยังคงเป็นแพลตฟอร์มเดียว (Claude Code) โดยการออกแบบ: ใช้แพลตฟอร์มชื่อ `agents` เมื่อคุณต้องการให้สกิลถูกค้นพบได้โดยเฟรมเวิร์กใด ๆ ที่อ่าน `.agents/skills`

Pi ไม่มี `PreToolUse` hook ดังนั้น `syag pi guard install` จึงลงทะเบียนส่วนขยาย Pi แบบเนทีฟ (ผ่าน `pi install <package directory>` ของ Pi เอง) ที่รัน `syag hook-guard` ที่ติดตั้งไว้ ก่อนการเรียก `read`, `grep`, `find` และ `bash` แบบค้นหาของ Pi การตัดสินกราฟสด/เก่าและการปฏิเสธการอ่านที่จัดทำดัชนีแล้วครั้งเดียวต่อเซสชันด้วย `SYAG_HOOK_STRICT=1` มาจากนโยบายเดียวกัน ดังนั้น Pi จึงมีพฤติกรรม hook ตรงกับ Claude Code คำแนะนำมาถึงในรูปข้อความนำทาง `<system-reminder source="syag">` ต้องใช้ Pi 0.58.4 หรือใหม่กว่า: เวอร์ชันก่อนหน้าปล่อยให้ข้อความนำทางข้ามส่วนที่เหลือของชุดการเรียกเครื่องมือแบบขนาน แพ็กเกจนี้มาพร้อมในการติดตั้ง Syag ดังนั้นให้ติดตั้ง Syag แบบถาวร (`uv tool install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` หรือ `pipx install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` ไม่ใช่ `uvx`) รีสตาร์ต Pi หลังติดตั้งหรืออัปเกรด และนำออกด้วย `syag pi guard uninstall` มีเพียงเป้าหมายไฟล์ในเครื่องเท่านั้นที่ถูกตรวจสอบ hook นี้ต้องการ `syag` อยู่บนรายการ `PATH` แบบสัมบูรณ์นอกโปรเจกต์ ถูกจำกัดไว้ที่การเรียกสองวินาที อินพุต 256 KiB/เอาต์พุต 64 KiB และ fail open แพ็กเกจเดียวกันยังโหลดใน [Oh My Pi](https://github.com/can1357/oh-my-pi) ด้วย: `omp plugin install "$(syag pi guard path)"` เส้นทางที่ลงทะเบียนมีเวอร์ชัน Python และ venv อยู่ด้วย ดังนั้นให้รัน `syag pi guard install` ใหม่หลังเปลี่ยนอย่างใดอย่างหนึ่ง และนำรายการเก่าออกด้วย `pi remove <old path>`

> Codex ใช้ `$syag` แทน `/syag`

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

## ทำให้ผู้ช่วยของคุณใช้กราฟเสมอ

รันสิ่งนี้หนึ่งครั้งในโปรเจกต์ของคุณหลังจากสร้างกราฟแล้ว:

รัน `syag <platform> install` หนึ่งครั้งในโปรเจกต์ของคุณ เช่น `syag claude install` หรือ `syag codex install` (หรือ `syag install --platform <name>`)

สิ่งนี้เขียนไฟล์การตั้งค่าขนาดเล็กที่บอกให้ผู้ช่วยของคุณปรึกษากราฟความรู้สำหรับคำถามเกี่ยวกับฐานโค้ด โดยเลือกการสืบค้นที่จำกัดขอบเขตอย่าง `syag query "<question>"` มากกว่าการอ่านรายงานทั้งฉบับหรือ grep ไฟล์ดิบ

- **แพลตฟอร์มแบบ Hook** (Claude Code, Gemini CLI): hook จะทำงานโดยอัตโนมัติก่อนการเรียกเครื่องมือแบบค้นหา (และบน Claude Code จะทำงานก่อนการอ่านไฟล์ซอร์สทีละไฟล์ผ่านเครื่องมือ Read/Glob ด้วย) และผลักผู้ช่วยของคุณไปสู่เส้นทางกราฟ
- **แพลตฟอร์มแบบไฟล์คำสั่ง** (Codex, OpenCode, Cursor ฯลฯ): ไฟล์คำสั่งแบบถาวร (`AGENTS.md`, `.cursor/rules/` ฯลฯ) ให้คำแนะนำแบบสืบค้นก่อนเดียวกัน

`GRAPH_REPORT.md` ยังคงใช้ได้สำหรับการทบทวนสถาปัตยกรรมในวงกว้าง

ไฟล์ที่แต่ละแพลตฟอร์มเขียนออกมาจริง ๆ (เช่น `CODEBUDDY.md` + `PreToolUse` hooks ของ CodeBuddy, `AGENTS.md` ของ Codex, ปลั๊กอิน `.kilo` แบบเนทีฟของ Kilo, กฎ `alwaysApply` ของ Cursor และอื่น ๆ) ครอบคลุมใน **[Always-on setup](../USER_GUIDE.md)**

หากต้องการนำ syag ออกจากทุกแพลตฟอร์มในครั้งเดียว: `syag uninstall` (เพิ่ม `--purge` เพื่อลบ `syag-out/` ด้วย) หรือใช้คำสั่งเฉพาะแพลตฟอร์ม (เช่น `syag claude uninstall`)

### สกิล CLI หรือคำสั่ง MCP?

คำสั่งที่ติดตั้งโดย `syag install` และคำสั่งที่มาพร้อมการเชื่อมต่อ Syag MCP อธิบายวิธีสืบค้นกราฟที่แตกต่างกัน:

| Setup | Guidance to use | Query access |
|---|---|---|
| CLI ในเครื่องและสกิลผู้ช่วยที่ติดตั้งไว้ | คำสั่งของแพลตฟอร์มที่เขียนโดย `syag install` | รัน `syag query`, `syag path` และ `syag explain` กับกราฟในเครื่อง (`syag-out/` โดยค่าเริ่มต้น) |
| เซิร์ฟเวอร์ Syag MCP ที่เชื่อมต่อ | คำสั่งของการเชื่อมต่อนั้นและเครื่องมือที่เซิร์ฟเวอร์นั้นแสดงรายการ | เรียกเครื่องมือ MCP ที่แสดงรายการกับกราฟที่การเชื่อมต่อนั้นให้บริการ ชื่อและคำอธิบายเครื่องมือมาจากเซิร์ฟเวอร์ |

ทั้งสองแบบส่งเสริมการสืบค้นกราฟแบบจำกัดขอบเขตก่อนการค้นหาซอร์สในวงกว้าง เลือกคำสั่งที่ตรงกับเครื่องมือที่ผู้ช่วยของคุณเข้าถึงได้จริง ไม่มีบล็อกใดสร้างกฎลำดับความสำคัญสากลสำหรับไฟล์คำสั่งของผู้ช่วยของคุณ หากคุณใช้ทั้งสองการผสานรวม ให้ระบุว่าแต่ละอันสืบค้นกราฟใด และเลือกเส้นทางการสืบค้นหลักหนึ่งเส้นทาง แทนการคัดลอกบล็อกคำสั่งแบบไม่มีเงื่อนไขสองบล็อกลงใน `AGENTS.md`

`syag install` ติดตั้งการผสานรวมผู้ช่วยในเครื่อง ไม่ได้สร้างการเชื่อมต่อ MCP ไคลเอนต์ MCP ไม่จำเป็นต้องรันการสืบค้น CLI ในเครื่องเพื่อใช้เซิร์ฟเวอร์ที่เชื่อมต่ออยู่ เซิร์ฟเวอร์ที่โฮสต์ในเครื่องยังคงต้องมีการติดตั้ง Syag และกราฟของตัวเอง ในขณะที่การเชื่อมต่อแบบโฮสต์อาจให้บริการกราฟที่ไม่มีอยู่ในไดเรกทอรีทำงานของไคลเอนต์ หากเครื่องมือที่คาดหวังหายไป ให้ตรวจสอบการติดตั้ง CLI หรือการเชื่อมต่อ MCP ที่เกี่ยวข้อง แทนการถือว่าคำสั่งของอีกการตั้งค่าหนึ่งใช้แทนกันได้

---

## เชื่อมต่อเอเจนต์ของคุณผ่าน MCP

Install the local MCP extra from the official source. Configure the client with the absolute path to the installed `syag-mcp` executable and `--graph /absolute/project/syag-out/graph.json`. No hosted account is required. For OpenCode 2.x, see the [release notes](https://github.com/TheHalfMoon/Syag/releases/tag/v0.1.0) and the local guide.

| เครื่องมือ | สิ่งที่มันทำ |
|---|---|
| `query_graph` | ถามคำถามเป็นภาษาธรรมดา แล้วได้กราฟย่อยที่เกี่ยวข้องกลับมา |
| `shortest_path` | ตามรอยว่าสองโหนดเชื่อมโยงกันอย่างไร |
| `get_node` / `get_neighbors` | ค้นหาโหนดหนึ่งและสิ่งที่มันเชื่อมโยงด้วย |
| `get_community` / `god_nodes` | ชุมชนที่ตรวจพบและฮับที่เชื่อมต่อมากที่สุด |
| `get_section` | อ่านพื้นที่ที่มีป้ายกำกับของกราฟ |
| `graph_stats` | ขนาด ภาษา และการแยกย่อยเส้นเชื่อมของกราฟ |

เซิร์ฟเวอร์ยังเปิดให้ใช้เครื่องมือ PR (`list_prs`, `get_pr_impact`, `triage_prs`) ด้วย เพื่อให้เอเจนต์ของคุณรีวิว pull request ด้วยบริบทของกราฟได้

---

## ในรายงานมีอะไร

`GRAPH_REPORT.md` สรุปคอมโพเนนต์ที่เชื่อมต่อมากที่สุด ระบบย่อย และเส้นทางสำคัญ สำหรับการทบทวนสถาปัตยกรรมในวงกว้าง กราฟถูกสร้างอย่างไรและมีอะไรอยู่ในนั้น: **[How syag works](../USER_GUIDE.md)**

---

## มันจัดการไฟล์อะไรได้บ้าง: ~40 languages

syag แยกวิเคราะห์ ~40 programming languages ในเครื่องด้วย tree-sitter AST และแมปเอกสาร, PDF, รูปภาพ และเสียง/วิดีโอ ผ่านการประมวลผลเชิงความหมายที่เป็นทางเลือก รายการฉบับเต็ม: **[Supported inputs](../USER_GUIDE.md)**

---

## คำสั่งที่ใช้บ่อย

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

ดู [การอ้างอิงคำสั่งฉบับเต็ม](#full-command-reference) ด้านล่าง

---

## การละเว้นไฟล์

syag เคารพ `.gitignore` และรองรับแพตเทิร์น `--exclude` และ `.syagignore` ระดับโปรเจกต์ รายละเอียด: **[Configuration](../USER_GUIDE.md)**

## การกำหนดค่าโปรเจกต์

สร้าง `.syagrc` ในรากของการสแกน สำหรับการตั้งค่าที่เป็นของโปรเจกต์ มากกว่าของการรันครั้งเดียว หนึ่ง `key=value` ต่อหนึ่งบรรทัด บรรทัดที่ขึ้นต้นด้วย `#` คือคอมเมนต์

**นามสกุลที่กำกวม** นามสกุลบางชนิดหมายถึงภาษาต่างกันในโปรเจกต์ต่างกัน: `.inc` เป็น PHP บน pfSense, เป็น Pascal ในทรี Delphi, เป็น SQL หรือแอสเซมบลีในที่อื่น; `.h` เป็น C หรือ C++; `.m` เป็น Objective-C หรือ MATLAB syag ต้องเลือกค่าเริ่มต้นแบบ global หนึ่งค่า และเมื่อเลือกผิด ไฟล์นั้นจะไม่ล้มเหลว: มันถูกแยกวิเคราะห์ด้วยภาษาผิด และให้โหนดโดยบังเอิญไม่กี่โหนด กราฟจึงดูเหมือนมีข้อมูลอยู่ ทั้งที่สัญลักษณ์จริงหายไป ประกาศว่านามสกุลนั้นหมายถึงอะไรใน repo ของคุณ:

```
# .syagrc
# A language name:
language.inc=php
# Or an extension syag already knows:
language.tpl=.ts
# Baked into the git hooks (see Team setup):
viz_node_limit=0
```

การประกาศนี้ไหลผ่านการจัดหมวดหมู่ การเลือกตัวสกัด ไวยากรณ์และการตีความ การ import, `syag watch` และแคช AST (ไฟล์ที่ถูกแยกวิเคราะห์ใหม่ภายใต้ภาษาอื่นจะไม่ใช้รายการเก่าซ้ำ) และ `.syagrc` เดียวกันถูกอ่านโดย `extract`, `update`, hooks, เซิร์ฟเวอร์ MCP และสกิล `/syag` การพิมพ์ผิดจะถูกรายงานครั้งเดียวบน stderr และการสแกนดำเนินต่อด้วยค่าเริ่มต้น การประกาศโต้ตอบกับการแคช การสร้างใหม่แบบ incremental และการตีความ import อย่างไร: **[Configuration](../USER_GUIDE.md)**

---

## การตั้งค่าสำหรับทีม

คอมมิตหรือแชร์กราฟเพื่อให้ทั้งทีมของคุณสืบค้นบริบทเดียวกัน และรีวิว pull request ด้วยบริบทของกราฟ ดู **[Share context with your team](../USER_GUIDE.md)** และ **[Review pull requests](../USER_GUIDE.md)**

---

## การใช้กราฟโดยตรง

นอกเหนือจากผู้ช่วย AI ของคุณ ให้สืบค้น `graph.json` โดยตรงจาก CLI ด้วย `syag query`, `syag path` และ `syag explain` ชื่อที่ตรงกับหลายโหนดจะถูกปฏิเสธโดยแสดงรายการตัวเลือก แทนการเดา สคริปต์สามารถอ่านผลลัพธ์ได้จากรหัสออก: `0` คือมีคำตอบ, `3` คือชื่อกำกวม, `4` คือไม่มีโหนดที่ตรงกัน ดู **[Ask better graph questions](../USER_GUIDE.md)** และ **[query reference](../USER_GUIDE.md)**

---

## ตัวแปรสภาพแวดล้อม

แบ็กเอนด์, API key, พฤติกรรม hook และการปรับจูน ถูกควบคุมด้วยตัวแปรสภาพแวดล้อม ตารางฉบับเต็ม: **[Configuration](../USER_GUIDE.md)**

---

## ความเป็นส่วนตัว

- **ไฟล์โค้ด**: ประมวลผลในเครื่องผ่าน tree-sitter ไม่มีอะไรออกจากเครื่องของคุณ คอร์พัสที่มีแต่โค้ดไม่ต้องใช้ API key: `syag extract` รันแบบออฟไลน์เต็มรูปแบบ ในรีโพแบบผสม ให้เพิ่ม `--code-only` เพื่อจัดทำดัชนีเฉพาะโค้ด และข้ามเอกสาร/PDF/รูปภาพที่มิฉะนั้นจะต้องใช้ LLM
- **วิดีโอ / เสียง**: ถอดเสียงในเครื่องด้วย faster-whisper ไม่มีอะไรออกจากเครื่องของคุณ
- **เอกสาร, PDF, รูปภาพ**: ถูกส่งไปยังผู้ช่วย AI ของคุณเพื่อการสกัดเชิงความหมาย (ผ่านสกิล `/syag` โดยใช้โมเดลใดก็ตามที่เซสชัน IDE ของคุณรันอยู่) `syag extract` แบบ headless ต้องการ `GEMINI_API_KEY` / `GOOGLE_API_KEY` (Gemini), `MOONSHOT_API_KEY` (Kimi), `ANTHROPIC_API_KEY` (Claude), `OPENAI_API_KEY` (OpenAI), `DEEPSEEK_API_KEY` (DeepSeek), อินสแตนซ์ Ollama ที่กำลังรัน (`OLLAMA_BASE_URL`), ข้อมูลรับรอง AWS ผ่าน provider chain มาตรฐาน (Bedrock - ไม่ต้องใช้ API key ใช้ IAM) หรือไบนารี CLI `claude` (Claude Code - ไม่ต้องใช้ API key ใช้การสมัครสมาชิก Claude ของคุณ) แฟล็ก `--dedup-llm` ใช้ key เดียวกัน
- **ที่ตั้งข้อมูล**: `syag extract` ตรวจจับโดยอัตโนมัติว่าจะใช้ provider ใด โดยอิงจากว่าตั้ง API key ใดไว้ (ลำดับความสำคัญ: Gemini → Kimi → Claude → OpenAI → DeepSeek → Azure → Bedrock → Ollama) สำหรับโค้ดที่มีข้อกำหนดด้านที่ตั้งข้อมูล ให้ใช้ `--backend ollama` (ในเครื่องเต็มรูปแบบ) หรือส่งแฟล็ก `--backend` อย่างชัดเจน Kimi (`MOONSHOT_API_KEY`) กำหนดเส้นทางไปยังเซิร์ฟเวอร์ Moonshot AI ในประเทศจีน
- **ไม่มีเทเลเมทรี** ไม่มีการติดตามการใช้งาน ไม่มีการวิเคราะห์
- **การบันทึกการสืบค้น**: ทุกการเรียก `syag query`, `syag path`, `syag explain` และ MCP `query_graph` ถูกบันทึกไปยัง `~/.cache/syag-queries.log` ในรูปแบบ JSON Lines (ไทม์สแตมป์, คำถาม, คอร์พัส, โหนดที่คืนมา, ระยะเวลา) การตอบกลับกราฟย่อยฉบับเต็มจะ **ไม่** ถูกเก็บโดยค่าเริ่มต้น ตั้ง `SYAG_QUERY_LOG_DISABLE=1` เพื่อเลือกไม่เข้าร่วม หรือ `SYAG_QUERY_LOG=/dev/null` เพื่อปิดเสียงโดยไม่ปิดเส้นทางโค้ด

---

## การแก้ปัญหา

ปัญหาการติดตั้งและการสกัดที่พบบ่อยและการแก้ไข: **[Troubleshooting](../USER_GUIDE.md)**

---

## การอ้างอิงคำสั่งฉบับเต็ม

ทุกคำสั่งและทุกแฟล็ก พร้อมตัวอย่าง: **[CLI reference](../USER_GUIDE.md)**

---

## Reference additions

See [the full technical reference](../REFERENCE.md) for additional labeling limits, query configuration, the latest CLI options and examples. Hosted features are outside the local release. The original translated technical material is adapted from the licensed donor; native-language review is pending. The bare install command defaults to Claude Code; select your platform explicitly. Set SYAG_BACKEND=none for deterministic code-only use, because a backend can be auto-detected. Prefer the local guide for the current tested workflow.
