# Syag — شروع سریع

Syag کد منبع و اسناد محلی را به گراف دانش قابل جستجو برای توسعه‌دهندگان و دستیارهای برنامه‌نویسی تبدیل می‌کند.

## نصب

Git و uv را نصب کنید. بسته هنوز در PyPI منتشر نشده است؛ از منبع رسمی استفاده کنید.

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"
syag --help
~~~

## تحلیل محلی

در پوشه پروژه، backend را روی none تنظیم کنید. تحلیل کد در این حالت به مدل یا API پولی نیاز ندارد.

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

## جستجو و یکپارچه‌سازی

نام توابع را با نام‌های واقعی پروژه جایگزین کنید و تنها یکپارچه‌سازی موردنیاز را انتخاب کنید. نتایج را بررسی کنید.

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## اطلاعات بیشتر

برای اسناد می‌توانید Ollama محلی را تنظیم کنید. راهنمای کامل MCP، خروجی‌ها، به‌روزرسانی و حریم خصوصی را توضیح می‌دهد. وب‌سایت و سرویس میزبانی‌شده هنوز در این نسخه نیستند.

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)

---

## What it does

آنچه به‌صورت آماده دریافت می‌کنید:

| Capability | What you get |
|---|---|
| **پرارتباط‌ترین اجزا** | مفاهیمی که همه‌چیز از میان آن‌ها جریان می‌یابد — هاب‌های گراف (که *god nodes* نیز نامیده می‌شوند) |
| **زیرسیستم‌ها** | گراف تقسیم‌شده به گروه‌های منسجم (Leiden *communities*)، هر کدام با یک برچسب بدون مدل زبانی |
| **پیوندهای میان‌فایلی** | `calls` / `imports` / `inherits` / `mixes_in` برطرف‌شده در حدود 40 زبان از طریق AST tree-sitter |
| **پرس‌وجو، مسیر، توضیح** | سؤالی بپرسید، مسیر میان دو چیز را ردیابی کنید، یا یک مفهوم را توضیح دهید، همه در برابر `graph.json` |
| **منطق + ارجاع‌های مستند** | توضیحات `# NOTE:` / `# WHY:` و استنادهای ADR/RFC به گره‌های درجه‌یک پیوندخورده به کد تبدیل می‌شوند |
| **فراتر از کد** | مستندات، فایل‌های PDF، تصاویر و ویدیو/صوت همگی در همان گراف نگاشت می‌شوند |
| **محلی‌محور** | کد به‌صورت محلی با tree-sitter تجزیه می‌شود (بدون مدل زبانی، هیچ‌چیز از دستگاه شما خارج نمی‌شود)؛ تنها گذر معنایی روی مستندات/رسانه یک بک‌اند را فرا می‌خواند، و فقط اگر شما یکی را پیکربندی کنید |

---

## چه زمانی به Syag روی بیاورید

وقتی نیاز دارید یک کدبیس را بفهمید، نه فقط آن را سرتاسر بخوانید، به گراف روی بیاورید:

| موقعیت | چه چیزی از Syag بپرسید |
|---|---|
| پیوستن به پروژه‌ای ناآشنا | "توضیح بده اجزای اصلی چگونه به هم متصل می‌شوند." |
| تغییر یک جزء مشترک | "فراخواننده‌ها و وابستگی‌هایش را ردیابی کن." |
| بررسی یک باگ | "مسیر میان این نقطهٔ پایانی و ذخیره‌سازی را نشان بده." |
| بازگشت به کار پیشین | "تصمیم‌های طراحی و یادداشت‌های مرتبط را پیدا کن." |

---

## Prerequisites

| Requirement | Minimum | Check | Install |
|---|---|---|---|
| Python | 3.11.5–3.14 | `python --version` | [python.org](https://www.python.org/downloads/) |
| uv *(recommended)* | any | `uv --version` | `curl -LsSf https://astral.sh/uv/install.sh \| sh` |
| pipx *(alternative)* | any | `pipx --version` | `pip install pipx` |

**نصب سریع macOS (Homebrew):**
```bash
brew install python@3.12 uv
```

**نصب سریع Windows:**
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

سپس یک بار `syag install` را اجرا کنید. این تشخیص می‌دهد کدام دستیار را اجرا می‌کنید و مهارت را ثبت می‌کند، بنابراین هیچ راه‌اندازی جداگانه‌ای برای هر دستیار لازم نیست. دستیار هوش مصنوعی خود را باز کنید و `/syag .` را تایپ کنید

برای نصب مهارت دستیار در مخزن کنونی به‌جای نمایهٔ کاربری
خود، `--project` را اضافه کنید:

```bash
syag install --project
syag install --project --platform codex
```

نصب‌های محدودشده به پروژه زیر دایرکتوری کنونی نوشته می‌شوند، برای مثال
`.claude/skills/syag/SKILL.md` یا `.agents/skills/syag/SKILL.md` (به‌علاوهٔ یک
جانبی `references/` که مهارت بنا به تقاضا بارگذاری می‌کند)، و
یک راهنمای `git add` را برای فایل‌هایی که می‌توان کامیت کرد چاپ می‌کنند.
فرمان‌های هر پلتفرم که از نصب‌های محدودشده به پروژه پشتیبانی می‌کنند همان پرچم را می‌پذیرند،
برای مثال `syag claude install --project` یا `syag codex install --project`.

> [!TIP]
> با `command not found`، یک مشکل `pip` روی Mac/Windows، نقل‌قول‌گذاری PowerShell، استفاده از `uvx`، ویژگی‌های خاص PATH در git-hook، یا حالت سخت‌گیرانه برخورد می‌کنید؟ به **[Installation](../USER_GUIDE.md)** و **[Troubleshooting](../USER_GUIDE.md)** مراجعه کنید.

<details>
<summary><b>Pick your platform</b> (20+ assistants, click to expand)</summary>

| Platform | Install command |
|----------|----------------|
| Claude Code (Linux/Mac) | `syag install` |
| Claude Code (Windows) | `syag install` (auto-detected) or `syag install --platform windows` |
| CodeBuddy | `syag install --platform codebuddy` |
| Codex | `syag install --platform codex` (با `$syag` فراخوانی کنید) |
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

کاربران Codex برای استخراج موازی به `multi_agent = true` زیر `[features]` در `~/.codex/config.toml` نیز نیاز دارند. CodeBuddy از همان سازوکار ابزار Agent و قلاب PreToolUse مانند Claude Code استفاده می‌کند. Factory Droid از ابزار `Task` برای اعزام موازی زیرعامل استفاده می‌کند. OpenClaw و Aider از استخراج ترتیبی استفاده می‌کنند (پشتیبانی از عامل موازی روی آن پلتفرم‌ها هنوز در مراحل اولیه است). Trae از ابزار Agent برای اعزام موازی زیرعامل استفاده می‌کند و از قلاب‌های `PreToolUse` پشتیبانی **نمی‌کند**، بنابراین AGENTS.md سازوکار همیشه‌روشن است.

`--platform agents` (نام مستعار `--platform skills`) مکان‌های عمومی و بین‌چارچوبی [Agent-Skills](https://github.com/anthropics/skills) را هدف می‌گیرد: مسیر کاربر-سراسری مشخصات `~/.agents/skills/` (که توسط `npx skills` و چارچوب‌های سازگار با مشخصات خوانده می‌شود) برای نصب سراسری، و `./.agents/skills/` برای نصب پروژه (`--project`). `syag install` ساده به‌طور طراحی‌شده تک‌پلتفرمی (Claude Code) باقی می‌ماند: هنگامی که می‌خواهید مهارت توسط هر چارچوبی که `.agents/skills` را می‌خواند قابل کشف باشد، از پلتفرم نام‌گذاری‌شدهٔ `agents` استفاده کنید.

Pi هیچ قلاب `PreToolUse` ندارد، بنابراین `syag pi guard install` یک افزونهٔ بومی Pi را ثبت می‌کند (از طریق `pi install <package directory>` خودِ Pi) که `syag hook-guard` نصب‌شده را پیش از فراخوان‌های `read`، `grep`، `find` و `bash` سبک-جست‌وجوی Pi اجرا می‌کند. تصمیم‌های گراف تازه/کهنه و ردِ خواندنِ نمایه‌شدهٔ یک‌بار-در-هر-نشست با `SYAG_HOOK_STRICT=1` از همان سیاست می‌آیند، بنابراین Pi با رفتار قلاب Claude Code مطابقت می‌کند؛ راهنمایی به‌صورت یک پیام هدایتی `<system-reminder source="syag">` می‌رسد. این به Pi 0.58.4 یا جدیدتر نیاز دارد: نسخه‌های پیشین اجازه می‌دادند یک پیام هدایتی از بقیهٔ یک دستهٔ فراخوان ابزار موازی صرف‌نظر کند. این بسته درون نصب Syag عرضه می‌شود، بنابراین Syag را به‌صورت پایدار نصب کنید (`uv tool install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` یا `pipx install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"`، نه `uvx`)، Pi را پس از نصب یا ارتقا دوباره راه‌اندازی کنید، و آن را با `syag pi guard uninstall` حذف کنید. تنها هدف‌های فایل محلی بازرسی می‌شوند؛ قلاب به `syag` روی یک ورودی `PATH` مطلق خارج از پروژه نیاز دارد، به یک فراخوان دو-ثانیه‌ای و 256 KiB-ورودی/64 KiB-خروجی محدود است، و به‌صورت باز شکست می‌خورد (fail open). همین بسته در [Oh My Pi](https://github.com/can1357/oh-my-pi) نیز بارگذاری می‌شود: `omp plugin install "$(syag pi guard path)"`. مسیر ثبت‌شده شامل نسخهٔ Python و venv است، بنابراین پس از تغییر هر یک `syag pi guard install` را دوباره اجرا کنید، و ورودی قدیمی را با `pi remove <old path>` حذف کنید.

> Codex به‌جای `/syag` از `$syag` استفاده می‌کند.

</details>

<details>
<summary><b>Optional extras</b> (install only what you need)</summary>

| Extra | What it adds | Install |
|---|---|---|
| `pdf` | استخراج PDF | `uv tool install "syag[pdf] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `office` | پشتیبانی `.docx` و `.xlsx` | `uv tool install "syag[office] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `google` | رندر Google Sheets | `uv tool install "syag[google] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `video` | رونویسی ویدیو/صوت (faster-whisper + yt-dlp) | `uv tool install "syag[video] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `mcp` | سرور stdio برای MCP | `uv tool install "syag[mcp] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `neo4j` | پشتیبانی ارسال به Neo4j | `uv tool install "syag[neo4j] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `falkordb` | پشتیبانی ارسال به FalkorDB | `uv tool install "syag[falkordb] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `svg` | خروجی گراف به‌صورت SVG | `uv tool install "syag[svg] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `leiden` | شناسایی جامعهٔ Leiden (graspologic روی Python < 3.13؛ بک‌اند بومی روی 3.13+) | `uv tool install "syag[leiden] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `ollama` | استنتاج محلی Ollama | `uv tool install "syag[ollama] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `openai` | واسط‌های OpenAI / سازگار با OpenAI | `uv tool install "syag[openai] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `gemini` | واسط Google Gemini | `uv tool install "syag[gemini] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `anthropic` | واسط Anthropic Claude (`--backend claude`، از `ANTHROPIC_API_KEY` استفاده می‌کند) | `uv tool install "syag[anthropic] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `bedrock` | AWS Bedrock (از IAM استفاده می‌کند، بدون کلید API) | `uv tool install "syag[bedrock] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `azure` | Azure OpenAI Service (`--backend azure`، از `AZURE_OPENAI_API_KEY` + `AZURE_OPENAI_ENDPOINT` استفاده می‌کند) | `uv tool install "syag[openai] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `sql` | استخراج شمای SQL | `uv tool install "syag[sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `postgres` | درون‌نگری زندهٔ PostgreSQL (`--postgres DSN`) | `uv tool install "syag[postgres] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `dm` | استخراج AST برای BYOND DreamMaker `.dm`/`.dme` (ممکن است در صورت نبود چرخ متناسب با پلتفرم شما به کامپایلر C + `python3-dev` نیاز داشته باشد) | `uv tool install "syag[dm] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `terraform` | استخراج AST برای Terraform / HCL `.tf`/`.tfvars`/`.hcl` | `uv tool install "syag[terraform] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `pascal` | استخراج AST برای Pascal / Delphi `.pas`/`.dpr`/`.dpk`/`.inc` (یال‌های دقیق‌تر `calls`/`inherits`؛ در صورت نبود به یک استخراج‌کنندهٔ regex بازمی‌گردد) | `uv tool install "syag[pascal] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `ocaml` | استخراج AST برای OCaml `.ml`/`.mli` | `uv tool install "syag[ocaml] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `commonlisp` | استخراج AST برای Common Lisp `.lisp`/`.cl`/`.lsp`/`.asd` | `uv tool install "syag[commonlisp] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `robot` | استخراج Robot Framework `.robot`/`.resource` (مجموعه‌ها، موارد آزمون، کلیدواژه‌ها، یال‌های فراخوان کلیدواژه و وارد کردن منبع/کتابخانه) | `uv tool install "syag[robot] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `chinese` | قطعه‌بندی پرس‌وجوی چینی (jieba) | `uv tool install "syag[chinese] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `all` | همهٔ موارد بالا | `uv tool install "syag[all] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |

</details>

---

## Make your assistant always use the graph

این را یک بار در پروژهٔ خود پس از ساخت یک گراف اجرا کنید:

`syag <platform> install` را یک بار در پروژهٔ خود اجرا کنید، برای مثال `syag claude install` یا `syag codex install` (یا `syag install --platform <name>`).

این یک فایل پیکربندی کوچک می‌نویسد که به دستیار شما می‌گوید برای پرسش‌های مربوط به کدبیس به گراف دانش رجوع کند و پرس‌وجوهای محدودشده مانند `syag query "<question>"` را بر خواندن کل گزارش یا grep کردن فایل‌های خام ترجیح دهد.

- **پلتفرم‌های قلاب** (Claude Code، Gemini CLI): یک قلاب به‌طور خودکار پیش از فراخوان‌های ابزار سبک-جست‌وجو (و در Claude Code، پیش از خواندن فایل‌های منبع یک‌به‌یک از طریق ابزارهای Read/Glob) فعال می‌شود و دستیار شما را به‌سوی مسیر گراف هدایت می‌کند.
- **پلتفرم‌های فایل-دستورالعمل** (Codex، OpenCode، Cursor و غیره): فایل‌های دستورالعمل پایدار (`AGENTS.md`، `.cursor/rules/` و غیره) همان راهنمایی پرس‌وجو-نخست را فراهم می‌کنند.

`GRAPH_REPORT.md` همچنان برای بازبینی گستردهٔ معماری در دسترس است.

اینکه دقیقاً هر پلتفرم چه فایل‌هایی می‌نویسد (`CODEBUDDY.md` + قلاب‌های `PreToolUse` برای CodeBuddy، `AGENTS.md` برای Codex، افزونهٔ بومی `.kilo` برای Kilo، قاعدهٔ `alwaysApply` برای Cursor، و غیره) در **[Always-on setup](../USER_GUIDE.md)** پوشش داده شده است.

برای حذف syag از همهٔ پلتفرم‌ها به‌یک‌باره: `syag uninstall` (برای حذف `syag-out/` نیز `--purge` را اضافه کنید). یا از فرمان هر پلتفرم استفاده کنید (برای مثال `syag claude uninstall`).

### CLI skills or MCP instructions?

دستورالعمل‌های نصب‌شده توسط `syag install` و آن‌هایی که با یک اتصال Syag MCP عرضه می‌شوند، راه‌های متفاوتی برای پرس‌وجوی یک گراف را توصیف می‌کنند:

| Setup | Guidance to use | Query access |
|---|---|---|
| CLI محلی و مهارت دستیار نصب‌شده | دستورالعمل‌های پلتفرم که توسط `syag install` نوشته می‌شوند | `syag query`، `syag path` و `syag explain` را در برابر گراف محلی (`syag-out/` به‌طور پیش‌فرض) اجرا کنید. |
| سرور Syag MCP متصل | دستورالعمل‌های اتصال و ابزارهایی که آن سرور فهرست می‌کند | ابزارهای MCP فهرست‌شده را در برابر گرافی که آن اتصال سرو می‌کند فراخوانی کنید. نام‌ها و توضیحات ابزار از سرور می‌آیند. |

هر دو، پرس‌وجوهای محدودشدهٔ گراف را پیش از جست‌وجوهای گستردهٔ منبع تشویق می‌کنند. دستورالعمل‌هایی را انتخاب کنید که با ابزارهایی که دستیار شما واقعاً می‌تواند به آن‌ها دسترسی داشته باشد مطابقت دارند؛ هیچ‌کدام از این بلوک‌ها یک قاعدهٔ تقدم جهانی برای فایل‌های دستورالعمل دستیار شما برقرار نمی‌کند. اگر از هر دو یکپارچه‌سازی استفاده می‌کنید، مشخص کنید هر کدام کدام گراف را پرس‌وجو می‌کند و یک مسیر پرس‌وجوی اصلی انتخاب کنید به‌جای کپی کردن دو بلوک دستورالعمل بی‌قیدوشرط در `AGENTS.md`.

`syag install` یکپارچه‌سازی دستیار محلی را نصب می‌کند؛ یک اتصال MCP برقرار نمی‌کند. یک کلاینت MCP برای استفاده از سرور متصل خود نیازی به اجرای پرس‌وجوهای CLI محلی ندارد. یک سرور میزبانی‌شده به‌صورت محلی همچنان به نصب و گراف Syag خودش نیاز دارد، در حالی که یک اتصال میزبانی‌شده ممکن است گرافی را سرو کند که در دایرکتوری کاری کلاینت حضور ندارد. اگر ابزارهای مورد انتظار غایب هستند، به‌جای آنکه دستورالعمل‌های راه‌اندازی دیگر را قابل‌تعویض بدانید، نصب CLI مربوطه یا اتصال MCP را بررسی کنید.

---

## عامل خود را از طریق MCP متصل کنید

Install the local MCP extra from the official source. Configure the client with the absolute path to the installed `syag-mcp` executable and `--graph /absolute/project/syag-out/graph.json`. No hosted account is required. For OpenCode 2.x, see the [release notes](https://github.com/TheHalfMoon/Syag/releases/tag/v0.1.0) and the local guide.

| ابزار | چه کاری انجام می‌دهد |
|---|---|
| `query_graph` | سؤالی به زبان طبیعی بپرسید و زیرگراف مرتبط را دریافت کنید |
| `shortest_path` | ردیابی کنید که دو گره چگونه به هم متصل می‌شوند |
| `get_node` / `get_neighbors` | یک گره و آنچه با آن در تماس است را جستجو کنید |
| `get_community` / `god_nodes` | خوشه‌های شناسایی‌شده و پرارتباط‌ترین هاب‌ها |
| `get_section` | یک ناحیهٔ برچسب‌خوردهٔ گراف را بخوانید |
| `graph_stats` | اندازه، زبان‌ها و تفکیک یال‌های گراف |

سرور همچنین ابزارهای درخواست کشش (`list_prs`، `get_pr_impact`، `triage_prs`) را در دسترس قرار می‌دهد تا عامل شما بتواند درخواست‌های کشش را با زمینهٔ گراف بررسی کند.

---

## What's in the report

`GRAPH_REPORT.md` پرارتباط‌ترین اجزا، زیرسیستم‌ها و مسیرهای کلیدی را برای بازبینی گستردهٔ معماری خلاصه می‌کند. اینکه گراف چگونه ساخته می‌شود و چه چیزی در بر دارد: **[How syag works](../USER_GUIDE.md)**.

---

## What files it handles: ~40 languages

syag حدود 40 زبان برنامه‌نویسی را به‌صورت محلی با AST tree-sitter تجزیه می‌کند، و مستندات، فایل‌های PDF، تصاویر و صوت/ویدیو را از طریق یک گذر معنایی اختیاری نگاشت می‌کند. فهرست کامل: **[Supported inputs](../USER_GUIDE.md)**.

---

## Common commands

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

[مرجع کامل فرمان‌ها](#full-command-reference) را در زیر ببینید.

---

## Ignoring files

syag به `.gitignore` احترام می‌گذارد و از الگوهای `--exclude` و یک `.syagignore` پروژه پشتیبانی می‌کند. جزئیات: **[Configuration](../USER_GUIDE.md)**.

## Project configuration

یک `.syagrc` در ریشهٔ اسکن برای تنظیماتی ایجاد کنید که به پروژه تعلق دارند نه به یک اجرا. هر خط یک `key=value`؛ خطوطی که با `#` آغاز می‌شوند توضیح هستند.

**پسوندهای مبهم.** برخی پسوندها در پروژه‌های مختلف به زبان‌های متفاوتی اشاره دارند: `.inc` در pfSense به PHP، در یک درخت Delphi به Pascal، و در جای دیگر به SQL یا اسمبلی اشاره دارد؛ `.h` به C یا C++؛ `.m` به Objective-C یا MATLAB. syag باید یک پیش‌فرض سراسری واحد را انتخاب کند، و وقتی اشتباه انتخاب می‌کند فایل شکست نمی‌خورد: به‌عنوان زبان نادرست تجزیه می‌شود و تعداد اندکی گره اتفاقی تولید می‌کند، بنابراین گراف پرجمعیت به‌نظر می‌رسد در حالی که نمادهای واقعی غایب‌اند. اعلام کنید پسوند در مخزن شما چه معنایی دارد:

```
# .syagrc
# A language name:
language.inc=php
# Or an extension syag already knows:
language.tpl=.ts
# Baked into the git hooks (see Team setup):
viz_node_limit=0
```

این اعلان از میان دسته‌بندی، انتخاب استخراج‌کننده، گرامر و برطرف‌سازی، واردات، `syag watch`، و حافظهٔ نهان AST جریان می‌یابد (فایلی که تحت زبان متفاوتی دوباره تجزیه شود هرگز از ورودی قدیمی دوباره استفاده نمی‌کند)، و همان `.syagrc` توسط `extract`، `update`، قلاب‌ها، سرور MCP و مهارت `/syag` خوانده می‌شود. یک غلط تایپی یک بار روی stderr گزارش می‌شود و اسکن با پیش‌فرض‌ها ادامه می‌یابد. اینکه اعلان‌ها چگونه با حافظهٔ نهان، بازسازی‌های افزایشی و برطرف‌سازی واردات تعامل می‌کنند: **[Configuration](../USER_GUIDE.md)**.

---

## Team setup

گراف را کامیت یا به اشتراک بگذارید تا کل تیم شما از همان زمینه پرس‌وجو کند، و درخواست‌های کشش را با زمینهٔ گراف بازبینی کنید. **[Share context with your team](../USER_GUIDE.md)** و **[Review pull requests](../USER_GUIDE.md)** را ببینید.

---

## Using the graph directly

فراتر از دستیار هوش مصنوعی خود، `graph.json` را مستقیماً از CLI با `syag query`، `syag path` و `syag explain` پرس‌وجو کنید. نامی که با چند گره مطابقت دارد به‌جای حدس زدن، با فهرست کردن نامزدها رد می‌شود. اسکریپت‌ها می‌توانند نتیجه را از کد خروج بخوانند: `0` یک پاسخ، `3` یک نام مبهم، `4` هیچ گره مطابق. **[Ask better graph questions](../USER_GUIDE.md)** و **[query reference](../USER_GUIDE.md)** را ببینید.

---

## Environment variables

بک‌اندها، کلیدهای API، رفتار قلاب و تنظیم از طریق متغیرهای محیطی کنترل می‌شوند. جدول کامل: **[Configuration](../USER_GUIDE.md)**.

---

## Privacy

- **فایل‌های کد**: به‌صورت محلی از طریق tree-sitter پردازش می‌شوند. هیچ‌چیز از دستگاه شما خارج نمی‌شود. یک پیکرهٔ تنها-کد به هیچ کلید API نیاز ندارد: `syag extract` کاملاً آفلاین اجرا می‌شود. روی یک مخزن ترکیبی، `--code-only` را اضافه کنید تا فقط کد را نمایه کنید و از مستندات/فایل‌های PDF/تصاویری که در غیر این صورت به یک مدل زبانی نیاز دارند صرف‌نظر کنید.
- **ویدیو / صوت**: به‌صورت محلی با faster-whisper رونویسی می‌شود. هیچ‌چیز از دستگاه شما خارج نمی‌شود.
- **مستندات، فایل‌های PDF، تصاویر**: برای استخراج معنایی به دستیار هوش مصنوعی شما ارسال می‌شوند (از طریق مهارت `/syag`، با استفاده از هر مدلی که نشست IDE شما اجرا می‌کند). `syag extract` بدون‌واسط به `GEMINI_API_KEY` / `GOOGLE_API_KEY` (Gemini)، `MOONSHOT_API_KEY` (Kimi)، `ANTHROPIC_API_KEY` (Claude)، `OPENAI_API_KEY` (OpenAI)، `DEEPSEEK_API_KEY` (DeepSeek)، یک نمونهٔ در حال اجرای Ollama (`OLLAMA_BASE_URL`)، اعتبارنامه‌های AWS از طریق زنجیرهٔ استاندارد ارائه‌دهنده (Bedrock - بدون نیاز به کلید API، از IAM استفاده می‌کند)، یا باینری `claude` CLI (Claude Code - بدون نیاز به کلید API، از اشتراک Claude شما استفاده می‌کند) نیاز دارد. پرچم `--dedup-llm` از همان کلید استفاده می‌کند.
- **اقامتگاه داده**: `syag extract` به‌طور خودکار بر اساس کلید API تنظیم‌شده تشخیص می‌دهد از کدام ارائه‌دهنده استفاده کند (اولویت: Gemini → Kimi → Claude → OpenAI → DeepSeek → Azure → Bedrock → Ollama). برای کدی با الزامات اقامتگاه داده، از `--backend ollama` (کاملاً محلی) استفاده کنید یا یک پرچم `--backend` صریح بدهید. Kimi (`MOONSHOT_API_KEY`) به سرورهای Moonshot AI در چین مسیریابی می‌کند.
- **بدون سنجش از راه دور**، بدون ردیابی استفاده، بدون تحلیل.
- **ثبت پرس‌وجو**: هر فراخوان `syag query`، `syag path`، `syag explain` و MCP `query_graph` در `~/.cache/syag-queries.log` با قالب JSON Lines ثبت می‌شود (برچسب زمانی، سؤال، پیکره، گره‌های بازگردانده‌شده، مدت). پاسخ‌های کامل زیرگراف به‌طور پیش‌فرض ذخیره **نمی‌شوند**. برای انصراف `SYAG_QUERY_LOG_DISABLE=1` را تنظیم کنید، یا `SYAG_QUERY_LOG=/dev/null` را برای خاموش کردن بدون غیرفعال کردن مسیر کد.

---

## Troubleshooting

مشکلات رایج نصب و استخراج و راه‌حل‌های آن‌ها: **[Troubleshooting](../USER_GUIDE.md)**.

---

## Full command reference

هر فرمان و هر پرچم، با مثال: **[CLI reference](../USER_GUIDE.md)**.

---

## Reference additions

See [the full technical reference](../REFERENCE.md) for additional labeling limits, query configuration, the latest CLI options and examples. Hosted features are outside the local release. The original translated technical material is adapted from the licensed donor; native-language review is pending. The bare install command defaults to Claude Code; select your platform explicitly. Set SYAG_BACKEND=none for deterministic code-only use, because a backend can be auto-detected. Prefer the local guide for the current tested workflow.
