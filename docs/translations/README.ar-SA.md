# Syag

Syag أداة مفتوحة المصدر لفهم المشاريع البرمجية وتحويل الشيفرة والمستندات إلى رسم معرفي قابل للبحث، واستخدامه مع مساعدي البرمجة. يعمل التحليل البنيوي للشيفرة محلياً دون نموذج ذكاء اصطناعي أو رسوم API.

## التثبيت

ثبّت Git وuv، ثم نفّذ:

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"
syag --help
~~~

هذه نسخة قيد التأهيل للإصدار 0.1.0. لم تُنشر الحزمة على PyPI بعد؛ استخدم المصدر الرسمي.

## إنشاء الرسم المعرفي

من داخل مشروعك، على Windows PowerShell:

~~~powershell
$env:SYAG_BACKEND = 'none'
syag extract . --code-only --max-workers 1
syag cluster-only . --no-label
~~~

على Linux وmacOS:

~~~sh
export SYAG_BACKEND=none
syag extract . --code-only --max-workers 1
syag cluster-only . --no-label
~~~

افتح syag-out/graph.html في المتصفح. يتوفر أيضاً الرسم الشجري وعرض تدفق الاستدعاءات دون اتصال خارجي:

~~~sh
syag tree
syag export callflow-html
~~~

## البحث والتكاملات

~~~sh
syag query "authentication"
syag explain "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

استبدل أسماء الدوال بما يوجد في مشروعك. اختر تكامل المساعد المناسب فقط، وراجع الملفات والخطافات الناتجة قبل استخدامها. يمكن تشغيل خادم MCP محلياً باستخدام syag-mcp، وتوصيله بالمساعد عن طريق مسارات مطلقة للبرنامج والرسم المعرفي.

## تحليل المستندات محلياً

بعد تثبيت Ollama وتشغيل خادمه المحلي:

~~~sh
ollama pull qwen2.5:3b
~~~

في PowerShell:

~~~powershell
$env:OLLAMA_BASE_URL = 'http://127.0.0.1:11434/v1'
$env:SYAG_BACKEND = 'ollama'
syag extract . --backend ollama --model qwen2.5:3b --max-workers 1 --max-concurrency 1 --api-timeout 180
~~~

في Bash أو Zsh استخدم export بدلاً من تعيين متغيرات PowerShell. يحتاج تنزيل النموذج أول مرة إلى الإنترنت. تحقق من صحة النتائج؛ قد يخطئ النموذج في العلاقات أو أسماء الكيانات.

## التحديث والتصدير والخصوصية

~~~sh
syag update .
syag watch .
syag export wiki
syag export obsidian
syag export graphml
syag export svg
~~~

أوقف المراقبة باستخدام Ctrl+C. استخدم .syagignore لاستبعاد الملفات الحساسة، وراجع الرسم والتقارير قبل مشاركتها. لا تستخدم مزوداً خارجياً لمعالجة محتوى خاص دون تصريح. لا توجد خدمة مستضافة أو اشتراكات ضمن الإصدار المحلي الحالي.

للتفاصيل الكاملة والأوامر والإعدادات المتقدمة، راجع [دليل الاستخدام الإنجليزي](../USER_GUIDE.md) و[البنية المعمارية](../../ARCHITECTURE.md) و[حالة التأهيل](../qualification/product-completion.md).

---

## What it does

ما تحصل عليه جاهزًا:

| Capability | What you get |
|---|---|
| **أكثر المكوّنات اتصالًا** | المفاهيم التي يتدفق كل شيء من خلالها — محاور الرسم البياني (تُسمّى أيضًا *god nodes*) |
| **الأنظمة الفرعية** | الرسم البياني مقسّم إلى مجموعات متماسكة (Leiden *communities*)، لكلٍّ منها تسمية بلا نموذج لغوي كبير |
| **Cross-file links** | `calls` / `imports` / `inherits` / `mixes_in` محلولة عبر ~40 لغة بواسطة tree-sitter AST |
| **Query, path, explain** | اطرح سؤالًا، أو تتبّع المسار بين شيئين، أو اشرح مفهومًا واحدًا، كل ذلك مقابل `graph.json` |
| **Rationale + doc refs** | تعليقات `# NOTE:` / `# WHY:` واستشهادات ADR/RFC تصبح عقدًا من الدرجة الأولى مرتبطة بالكود |
| **Beyond code** | المستندات وملفات PDF والصور والفيديو/الصوت كلها تُرسم في الرسم البياني ذاته |
| **Local-first** | يُحلَّل الكود محليًا بـ tree-sitter (بلا نموذج لغوي كبير، ولا شيء يغادر جهازك)؛ فقط التمريرة الدلالية على المستندات/الوسائط تستدعي خلفية، وفقط إذا هيّأت واحدة |

---

## متى تلجأ إلى Syag

الجأ إلى الرسم البياني حين تحتاج إلى فهم قاعدة كود، لا مجرد قراءتها سطرًا سطرًا:

| الموقف | ماذا تسأل Syag |
|---|---|
| الانضمام إلى مشروع غير مألوف | "اشرح كيف تترابط المكوّنات الرئيسية." |
| تغيير مكوّن مشترك | "تتبّع مستدعيه وتبعياته." |
| التحقيق في خطأ | "أظهر المسار بين نقطة النهاية هذه والتخزين." |
| العودة إلى عمل سابق | "اعثر على قرارات التصميم والملاحظات ذات الصلة." |

---

## Prerequisites

| Requirement | Minimum | Check | Install |
|---|---|---|---|
| Python | 3.11.5–3.14 | `python --version` | [python.org](https://www.python.org/downloads/) |
| uv *(recommended)* | any | `uv --version` | `curl -LsSf https://astral.sh/uv/install.sh \| sh` |
| pipx *(alternative)* | any | `pipx --version` | `pip install pipx` |

**تثبيت سريع على macOS (Homebrew):**
```bash
brew install python@3.12 uv
```

**تثبيت سريع على Windows:**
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

ثم شغّل `syag install` مرة واحدة. يكتشف المساعد الذي تشغّله ويسجّل المهارة، فلا يوجد إعداد لكل مساعد. افتح مساعد الذكاء الاصطناعي لديك واكتب `/syag .`

لتثبيت مهارة المساعد داخل المستودع الحالي بدلًا من ملف تعريف
المستخدم، أضف `--project`:

```bash
syag install --project
syag install --project --platform codex
```

يكتب التثبيت محدد النطاق بالمشروع تحت الدليل الحالي، على سبيل المثال
`.claude/skills/syag/SKILL.md` أو `.agents/skills/syag/SKILL.md` (إضافة إلى
ملحق `references/` تحمّله المهارة عند الطلب)، و
يطبع تلميح `git add` للملفات القابلة للإيداع.
الأوامر الخاصة بكل منصة التي تدعم التثبيت محدد النطاق بالمشروع تقبل الراية ذاتها،
على سبيل المثال `syag claude install --project` أو `syag codex install --project`.

> [!TIP]
> تواجه `command not found`، أو مشكلة `pip` على Mac/Windows، أو اقتباس PowerShell، أو استخدام `uvx`، أو مشاكل PATH في خطاف git، أو الوضع الصارم؟ راجع **[Installation](../USER_GUIDE.md)** و**[Troubleshooting](../USER_GUIDE.md)**.

<details>
<summary><b>Pick your platform</b> (20+ assistants, click to expand)</summary>

| Platform | Install command |
|----------|----------------|
| Claude Code (Linux/Mac) | `syag install` |
| Claude Code (Windows) | `syag install` (auto-detected) or `syag install --platform windows` |
| CodeBuddy | `syag install --platform codebuddy` |
| Codex | `syag install --platform codex` (استدعِ بـ `$syag`) |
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

يحتاج مستخدمو Codex أيضًا إلى `multi_agent = true` ضمن `[features]` في `~/.codex/config.toml` من أجل الاستخراج المتوازي. يستخدم CodeBuddy آلية أداة Agent وخطاف PreToolUse ذاتها التي يستخدمها Claude Code. يستخدم Factory Droid أداة `Task` لإرسال الوكلاء الفرعيين المتوازيين. يستخدم OpenClaw وAider استخراجًا تسلسليًا (دعم الوكلاء المتوازيين ما يزال مبكرًا على تلك المنصات). يستخدم Trae أداة Agent لإرسال الوكلاء الفرعيين المتوازيين و**لا** يدعم خطافات `PreToolUse`، لذا فإن AGENTS.md هي الآلية دائمة التشغيل.

تستهدف `--platform agents` (المرادف `--platform skills`) مواقع [Agent-Skills](https://github.com/anthropics/skills) العابرة للأُطر العامة: موقع المواصفة العام للمستخدم `~/.agents/skills/` (يقرؤه `npx skills` والأُطر المتوافقة مع المواصفة) للتثبيت العام، و`./.agents/skills/` للتثبيت محدد النطاق بالمشروع (`--project`). يبقى `syag install` المجرد أحادي المنصة (Claude Code) عن قصد: استخدم منصة `agents` المسماة حين تريد أن تكون المهارة قابلة للاكتشاف بأي إطار يقرأ `.agents/skills`.

لا يملك Pi خطاف `PreToolUse`، لذا يسجّل `syag pi guard install` امتداد Pi أصليًا (عبر أمر Pi الخاص `pi install <package directory>`) يشغّل `syag hook-guard` المثبّت قبل استدعاءات Pi لـ `read` و`grep` و`find` واستدعاءات `bash` ذات نمط البحث. قرارات الرسم البياني الطازج/القديم ورفض القراءة المفهرسة مرة واحدة لكل جلسة عبر `SYAG_HOOK_STRICT=1` تأتي من السياسة ذاتها، فيطابق Pi سلوك خطاف Claude Code؛ ويصل التوجيه كرسالة تسيير `<system-reminder source="syag">`. يحتاج إلى Pi 0.58.4 أو أحدث: الإصدارات الأقدم تجعل رسالة التسيير تتخطى بقية دفعة استدعاءات الأدوات المتوازية. تُشحن الحزمة داخل تثبيت Syag، لذا ثبّت Syag بشكل دائم (`uv tool install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` أو `pipx install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"`، لا `uvx`)، وأعد تشغيل Pi بعد التثبيت أو الترقية، وأزله بـ `syag pi guard uninstall`. تُفحص أهداف الملفات المحلية فقط؛ ويحتاج الخطاف إلى `syag` على مدخل `PATH` مطلق خارج المشروع، وهو مقيّد باستدعاء مدته ثانيتان بحجم 256 كيبي داخلًا/64 كيبي خارجًا، ويفشل مفتوحًا. تُحمّل الحزمة ذاتها أيضًا في [Oh My Pi](https://github.com/can1357/oh-my-pi): `omp plugin install "$(syag pi guard path)"`. يحتوي المسار المسجَّل على إصدار Python والبيئة الافتراضية، لذا أعد تشغيل `syag pi guard install` بعد تغيير أيٍّ منهما، وأزل المدخل القديم بـ `pi remove <old path>`.

> يستخدم Codex `$syag` بدلًا من `/syag`.

</details>

<details>
<summary><b>Optional extras</b> (install only what you need)</summary>

| Extra | What it adds | Install |
|---|---|---|
| `pdf` | استخراج PDF | `uv tool install "syag[pdf] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `office` | دعم `.docx` و`.xlsx` | `uv tool install "syag[office] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `google` | عرض Google Sheets | `uv tool install "syag[google] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `video` | نسخ الفيديو/الصوت (faster-whisper + yt-dlp) | `uv tool install "syag[video] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `mcp` | خادم MCP عبر stdio | `uv tool install "syag[mcp] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `neo4j` | دعم الدفع إلى Neo4j | `uv tool install "syag[neo4j] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `falkordb` | دعم الدفع إلى FalkorDB | `uv tool install "syag[falkordb] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `svg` | تصدير الرسم البياني بصيغة SVG | `uv tool install "syag[svg] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `leiden` | اكتشاف مجتمعات Leiden (graspologic على Python < 3.13؛ خلفية أصلية على 3.13+) | `uv tool install "syag[leiden] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `ollama` | استدلال Ollama المحلي | `uv tool install "syag[ollama] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `openai` | واجهات OpenAI / المتوافقة مع OpenAI | `uv tool install "syag[openai] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `gemini` | واجهة Google Gemini | `uv tool install "syag[gemini] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `anthropic` | واجهة Anthropic Claude (`--backend claude`، تستخدم `ANTHROPIC_API_KEY`) | `uv tool install "syag[anthropic] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `bedrock` | AWS Bedrock (يستخدم IAM، بلا مفتاح API) | `uv tool install "syag[bedrock] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `azure` | خدمة Azure OpenAI (`--backend azure`، تستخدم `AZURE_OPENAI_API_KEY` + `AZURE_OPENAI_ENDPOINT`) | `uv tool install "syag[openai] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `sql` | استخراج مخطط SQL | `uv tool install "syag[sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `postgres` | استبطان PostgreSQL حي (`--postgres DSN`) | `uv tool install "syag[postgres] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `dm` | استخراج BYOND DreamMaker `.dm`/`.dme` AST (قد يحتاج مترجم C + `python3-dev` إن لم تطابق أي عجلة منصتك) | `uv tool install "syag[dm] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `terraform` | استخراج Terraform / HCL `.tf`/`.tfvars`/`.hcl` AST | `uv tool install "syag[terraform] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `pascal` | استخراج Pascal / Delphi `.pas`/`.dpr`/`.dpk`/`.inc` AST (حواف `calls`/`inherits` أدق؛ يرجع إلى مستخرج regex عند غيابه) | `uv tool install "syag[pascal] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `ocaml` | استخراج OCaml `.ml`/`.mli` AST | `uv tool install "syag[ocaml] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `commonlisp` | استخراج Common Lisp `.lisp`/`.cl`/`.lsp`/`.asd` AST | `uv tool install "syag[commonlisp] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `robot` | استخراج Robot Framework `.robot`/`.resource` (المجموعات، حالات الاختبار، الكلمات المفتاحية، حواف استدعاء الكلمات المفتاحية واستيراد الموارد/المكتبات) | `uv tool install "syag[robot] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `chinese` | تقطيع الاستعلام الصيني (jieba) | `uv tool install "syag[chinese] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `all` | كل ما سبق | `uv tool install "syag[all] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |

</details>

---

## Make your assistant always use the graph

شغّل هذا مرة واحدة في مشروعك بعد بناء رسم بياني:

شغّل `syag <platform> install` مرة واحدة في مشروعك، على سبيل المثال `syag claude install` أو `syag codex install` (أو `syag install --platform <name>`).

يكتب هذا ملف ضبط صغيرًا يخبر مساعدك أن يستشير الرسم البياني المعرفي في أسئلة قاعدة الكود، مفضّلًا الاستعلامات محددة النطاق مثل `syag query "<question>"` على قراءة التقرير الكامل أو البحث بـ grep في الملفات الخام.

- **منصات الخطاف** (Claude Code وGemini CLI): يُطلَق خطاف تلقائيًا قبل استدعاءات الأدوات ذات نمط البحث (وعلى Claude Code، قبل قراءة ملفات المصدر واحدًا تلو الآخر عبر أداتَي Read/Glob) ويوجّه مساعدك نحو مسار الرسم البياني.
- **منصات ملف التعليمات** (Codex وOpenCode وCursor وغيرها): توفر ملفات التعليمات الدائمة (`AGENTS.md` و`.cursor/rules/` وغيرها) التوجيه ذاته المفضّل للاستعلام أولًا.

ما يزال `GRAPH_REPORT.md` متاحًا لمراجعة معمارية عامة.

الملفات التي تكتبها كل منصة بالضبط (ملف CodeBuddy `CODEBUDDY.md` + خطافات `PreToolUse`، وملف Codex `AGENTS.md`، وإضافة Kilo الأصلية `.kilo`، وقاعدة Cursor `alwaysApply`، وهكذا) مشروحة في **[Always-on setup](../USER_GUIDE.md)**.

لإزالة syag من كل المنصات دفعة واحدة: `syag uninstall` (أضف `--purge` لحذف `syag-out/` أيضًا). أو استخدم الأمر الخاص بكل منصة (مثل `syag claude uninstall`).

### CLI skills or MCP instructions?

تصف التعليمات التي يثبّتها `syag install` وتلك المرفقة باتصال Syag MCP طرقًا مختلفة لاستعلام رسم بياني:

| Setup | Guidance to use | Query access |
|---|---|---|
| CLI محلي ومهارة مساعد مثبّتة | تعليمات المنصة التي يكتبها `syag install` | شغّل `syag query` و`syag path` و`syag explain` مقابل الرسم البياني المحلي (`syag-out/` افتراضيًا). |
| خادم Syag MCP متصل | تعليمات الاتصال والأدوات التي يسردها ذلك الخادم | استدعِ أدوات MCP المسرودة مقابل الرسم البياني الذي يخدمه ذلك الاتصال. أسماء الأدوات وأوصافها تأتي من الخادم. |

كلاهما يشجّع الاستعلامات محددة النطاق على الرسم البياني قبل عمليات البحث الواسعة في المصدر. اختر التعليمات التي تطابق الأدوات التي يستطيع مساعدك الوصول إليها فعلًا؛ ولا تؤسس أي من الكتلتين قاعدة أسبقية شاملة لملفات تعليمات مساعدك. إذا استخدمت كلا التكاملين، فحدّد أي رسم بياني يستعلم عنه كل منهما واختر مسار استعلام أساسيًا بدلًا من نسخ كتلتَي تعليمات غير مشروطتين إلى `AGENTS.md`.

يثبّت `syag install` تكامل المساعد المحلي؛ ولا يؤسس اتصال MCP. لا يحتاج عميل MCP إلى تشغيل استعلامات CLI محلية لاستخدام خادمه المتصل. خادم مستضاف محليًا ما يزال يحتاج إلى تثبيت Syag ورسم بياني خاص به، بينما قد يخدم اتصال مستضاف رسمًا بيانيًا غير موجود في دليل عمل العميل. إذا كانت الأدوات المتوقعة مفقودة، فتحقق من تثبيت CLI أو اتصال MCP المعني بدلًا من معاملة تعليمات الإعداد الآخر على أنها قابلة للتبادل.

---

## وصل وكيلك عبر MCP

Install the local MCP extra from the official source. Configure the client with the absolute path to the installed `syag-mcp` executable and `--graph /absolute/project/syag-out/graph.json`. No hosted account is required. For OpenCode 2.x, see the [release notes](https://github.com/TheHalfMoon/Syag/releases/tag/v0.1.0) and the local guide.

| الأداة | ماذا تفعل |
|---|---|
| `query_graph` | اطرح سؤالًا بلغة طبيعية، واحصل على الرسم البياني الفرعي ذي الصلة |
| `shortest_path` | تتبّع كيفية اتصال عقدتين |
| `get_node` / `get_neighbors` | ابحث عن عقدة وما تتصل به |
| `get_community` / `god_nodes` | العناقيد المكتشفة والمحاور الأكثر اتصالًا |
| `get_section` | اقرأ منطقة موسومة من الرسم البياني |
| `graph_stats` | الحجم واللغات وتوزيع الحواف للرسم البياني |

يكشف الخادم أيضًا أدوات طلبات السحب (`list_prs`، `get_pr_impact`، `triage_prs`) حتى يتمكن وكيلك من مراجعة طلبات السحب مع سياق الرسم البياني.

---

## What's in the report

يلخّص `GRAPH_REPORT.md` أكثر المكوّنات اتصالًا، والأنظمة الفرعية، والمسارات الرئيسية لمراجعة معمارية عامة. كيف يُبنى الرسم البياني وما يحتويه: **[How syag works](../USER_GUIDE.md)**.

---

## What files it handles: ~40 languages

يحلل syag ~40 لغة برمجة محليًا بـ tree-sitter AST، ويرسم المستندات وملفات PDF والصور والصوت/الفيديو عبر تمريرة دلالية اختيارية. القائمة الكاملة: **[Supported inputs](../USER_GUIDE.md)**.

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

راجع [المرجع الكامل للأوامر](#full-command-reference) أدناه.

---

## Ignoring files

يحترم syag ملف `.gitignore` ويدعم أنماط `--exclude` وملف مشروع `.syagignore`. التفاصيل: **[Configuration](../USER_GUIDE.md)**.

## Project configuration

أنشئ ملف `.syagrc` في جذر الفحص لإعدادات تخص المشروع لا تشغيلة واحدة. `key=value` واحد لكل سطر؛ والأسطر التي تبدأ بـ `#` تعليقات.

**الامتدادات الغامضة.** بعض الامتدادات تعني لغات مختلفة في مشاريع مختلفة: `.inc` هو PHP على pfSense، وPascal في شجرة Delphi، وSQL أو تجميعية في غيرها؛ و`.h` هو C أو C++؛ و`.m` هو Objective-C أو MATLAB. على syag أن يختار افتراضًا عامًا واحدًا، وحين يختار خطأً لا يفشل الملف: يُحلَّل كاللغة الخاطئة ويعطي حفنة من العقد العرضية، فيبدو الرسم البياني مأهولًا بينما الرموز الحقيقية مفقودة. صرّح بما يعنيه الامتداد في مستودعك:

```
# .syagrc
# A language name:
language.inc=php
# Or an extension syag already knows:
language.tpl=.ts
# Baked into the git hooks (see Team setup):
viz_node_limit=0
```

يتدفق التصريح عبر التصنيف، واختيار المستخرج، والقواعد والتحليل، والاستيرادات، و`syag watch`، وذاكرة AST المؤقتة (ملف يُعاد تحليله بلغة مختلفة لا يعيد استخدام المدخل القديم أبدًا)، ويُقرأ `.syagrc` ذاته بواسطة `extract` و`update` والخطافات وخادم MCP ومهارة `/syag`. يُبلَّغ عن الخطأ المطبعي مرة واحدة على stderr ويستمر الفحص بالافتراضات. كيف تتفاعل التصريحات مع التخزين المؤقت، وإعادة البناء التراكمي، وتحليل الاستيراد: **[Configuration](../USER_GUIDE.md)**.

---

## Team setup

أودِع الرسم البياني أو شاركه ليستعلم فريقك كله عن السياق ذاته، وراجع طلبات السحب بسياق الرسم البياني. راجع **[Share context with your team](../USER_GUIDE.md)** و**[Review pull requests](../USER_GUIDE.md)**.

---

## Using the graph directly

إلى جانب مساعد الذكاء الاصطناعي لديك، استعلم عن `graph.json` مباشرة من CLI بـ `syag query` و`syag path` و`syag explain`. الاسم الذي يطابق عدة عقد يُرفض بسرد المرشحين بدلًا من التخمين. يمكن للسكربتات قراءة النتيجة من رمز الخروج: `0` إجابة، `3` اسم غامض، `4` لا عقدة مطابقة. راجع **[Ask better graph questions](../USER_GUIDE.md)** و**[query reference](../USER_GUIDE.md)**.

---

## Environment variables

تُتحكَّم الخلفيات ومفاتيح API وسلوك الخطاف والضبط بمتغيرات البيئة. الجدول الكامل: **[Configuration](../USER_GUIDE.md)**.

---

## Privacy

- **ملفات الكود**: تُعالَج محليًا عبر tree-sitter. لا شيء يغادر جهازك. لا يتطلب مجموعة أكواد فقط أي مفتاح API: يعمل `syag extract` بلا اتصال بالكامل. على مستودع مختلط، أضف `--code-only` لفهرسة الكود فقط وتخطي المستندات/ملفات PDF/الصور التي كانت ستحتاج نموذجًا لغويًا كبيرًا لولا ذلك.
- **الفيديو / الصوت**: يُنسخ محليًا بـ faster-whisper. لا شيء يغادر جهازك.
- **المستندات وملفات PDF والصور**: تُرسل إلى مساعد الذكاء الاصطناعي لديك للاستخراج الدلالي (عبر مهارة `/syag`، باستخدام أي نموذج تشغّله جلسة بيئتك). يتطلب `syag extract` بلا واجهة `GEMINI_API_KEY` / `GOOGLE_API_KEY` (Gemini)، أو `MOONSHOT_API_KEY` (Kimi)، أو `ANTHROPIC_API_KEY` (Claude)، أو `OPENAI_API_KEY` (OpenAI)، أو `DEEPSEEK_API_KEY` (DeepSeek)، أو مثيل Ollama قيد التشغيل (`OLLAMA_BASE_URL`)، أو بيانات اعتماد AWS عبر سلسلة المزود القياسية (Bedrock - بلا حاجة لمفتاح API، يستخدم IAM)، أو ثنائي `claude` CLI (Claude Code - بلا حاجة لمفتاح API، يستخدم اشتراك Claude لديك). تستخدم راية `--dedup-llm` المفتاح ذاته.
- **إقامة البيانات**: يكتشف `syag extract` تلقائيًا أي مزود يستخدم بناءً على مفتاح API المضبوط (الأولوية: Gemini → Kimi → Claude → OpenAI → DeepSeek → Azure → Bedrock → Ollama). للكود ذي متطلبات إقامة البيانات، استخدم `--backend ollama` (محلي بالكامل) أو مرّر راية `--backend` صريحة. يوجّه Kimi (`MOONSHOT_API_KEY`) إلى خوادم Moonshot AI في الصين.
- **بلا قياس عن بُعد**، ولا تتبع استخدام، ولا تحليلات.
- **تسجيل الاستعلامات**: يُسجَّل كل استدعاء `syag query` و`syag path` و`syag explain` وMCP `query_graph` إلى `~/.cache/syag-queries.log` بصيغة JSON Lines (الطابع الزمني، السؤال، المجموعة، العقد المُعادة، المدة). استجابات الرسم البياني الفرعي الكاملة **لا** تُخزَّن افتراضيًا. اضبط `SYAG_QUERY_LOG_DISABLE=1` للانسحاب، أو `SYAG_QUERY_LOG=/dev/null` للإسكات دون تعطيل مسار الكود.

---

## Troubleshooting

مشاكل التثبيت والاستخراج الشائعة وإصلاحاتها: **[Troubleshooting](../USER_GUIDE.md)**.

---

## Full command reference

كل أمر وراية، مع أمثلة: **[CLI reference](../USER_GUIDE.md)**.

---

## Reference additions

See [the full technical reference](../REFERENCE.md) for additional labeling limits, query configuration, the latest CLI options and examples. Hosted features are outside the local release. The original translated technical material is adapted from the licensed donor; native-language review is pending. The bare install command defaults to Claude Code; select your platform explicitly. Set SYAG_BACKEND=none for deterministic code-only use, because a backend can be auto-detected. Prefer the local guide for the current tested workflow.
