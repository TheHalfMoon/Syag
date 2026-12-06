# Syag — התחלה מהירה

Syag הופך קוד מקור ומסמכים מקומיים לגרף ידע שניתן לחיפוש עבור מפתחים ועוזרי תכנות.

## התקנה

התקינו Git ו-uv. החבילה עדיין לא פורסמה ב-PyPI; השתמשו במקור הרשמי.

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"
syag --help
~~~

## ניתוח מקומי

בתיקיית הפרויקט הגדירו את ה-backend לערך none. ניתוח הקוד אינו דורש מודל או API בתשלום.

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

## חיפוש ושילוב

החליפו את שמות הפונקציות בשמות מהפרויקט ובחרו רק את השילוב הדרוש. בדקו את התוצאות.

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## מידע נוסף

אפשר להגדיר Ollama מקומי למסמכים. המדריך המלא מתאר MCP, ייצוא, עדכונים ופרטיות. האתר והשירות המתארח עדיין אינם כלולים.

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)

---

## מה זה עושה

מה אתם מקבלים מהקופסה:

| יכולת | מה אתם מקבלים |
|---|---|
| **הרכיבים המחוברים ביותר** | המושגים שדרכם הכל זורם — מרכזי הגרף (נקראים גם *god nodes*) |
| **תת-מערכות** | הגרף מחולק לקבוצות מלוכדות (Leiden *communities*), לכל אחת תווית ללא LLM |
| **קישורים חוצי-קבצים** | `calls` / `imports` / `inherits` / `mixes_in` נפתרים על פני ~40 שפות באמצעות tree-sitter AST |
| **Query, path, explain** | שאלו שאלה, עקבו אחר הנתיב בין שני דברים, או הסבירו מושג אחד, הכל מול `graph.json` |
| **נימוקים + הפניות למסמכים** | הערות `# NOTE:` / `# WHY:` וציטוטי ADR/RFC הופכים לצמתים מהשורה הראשונה המקושרים לקוד |
| **מעבר לקוד** | מסמכים, PDFs, תמונות, ווידאו/אודיו, כולם ממופים לאותו גרף |
| **מקומי-ראשון** | הקוד מנותח מקומית עם tree-sitter (ללא LLM, שום דבר לא עוזב את המכונה שלכם); רק המעבר הסמנטי על מסמכים/מדיה פונה לשרת עורפי, ורק אם הגדרתם אחד |

---

## מתי לפנות ל-Syag

פנו לגרף כשאתם צריכים להבין בסיס קוד, לא רק לקרוא אותו מתחילתו ועד סופו:

| מצב | מה לשאול את Syag |
|---|---|
| הצטרפות לפרויקט לא מוכר | "הסבירו כיצד הרכיבים המרכזיים מתחברים." |
| שינוי רכיב משותף | "עקבו אחר הקוראים לו והתלויות שלו." |
| חקירת באג | "הציגו את הנתיב בין נקודת הקצה הזו לאחסון." |
| חזרה לעבודה קודמת | "מצאו את החלטות העיצוב וההערות הרלוונטיות." |

---

## דרישות מקדימות

| דרישה | מינימום | בדיקה | התקנה |
|---|---|---|---|
| Python | 3.11.5–3.14 | `python --version` | [python.org](https://www.python.org/downloads/) |
| uv *(מומלץ)* | כל גרסה | `uv --version` | `curl -LsSf https://astral.sh/uv/install.sh \| sh` |
| pipx *(חלופה)* | כל גרסה | `pipx --version` | `pip install pipx` |

**התקנה מהירה ל-macOS (Homebrew):**
```bash
brew install python@3.12 uv
```

**התקנה מהירה ל-Windows:**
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

לאחר מכן הריצו `syag install` פעם אחת. הוא מזהה איזה עוזר אתם מריצים ורושם את המיומנות, כך שאין הגדרה לכל עוזר בנפרד. פתחו את עוזר ה-AI שלכם והקלידו `/syag .`

כדי להתקין את מיומנות העוזר למאגר הנוכחי במקום לפרופיל המשתמש שלכם, הוסיפו `--project`:

```bash
syag install --project
syag install --project --platform codex
```

התקנות בהיקף פרויקט נכתבות תחת הספרייה הנוכחית, לדוגמה `.claude/skills/syag/SKILL.md` או `.agents/skills/syag/SKILL.md` (בתוספת סייד-קאר `references/` שהמיומנות טוענת לפי דרישה), ומדפיסות רמז `git add` לקבצים שניתן לבצע להם commit. פקודות ספציפיות לפלטפורמה שתומכות בהתקנות בהיקף פרויקט מקבלות את אותו דגל, לדוגמה `syag claude install --project` או `syag codex install --project`.

> [!TIP]
> נתקלתם ב-`command not found`, בבעיית `pip` ב-Mac/Windows, בציטוט ב-PowerShell, בשימוש ב-`uvx`, בתקלות PATH של git-hook, או במצב מחמיר? ראו **[התקנה](../USER_GUIDE.md)** ו-**[פתרון תקלות](../USER_GUIDE.md)**.

<details>
<summary><b>בחרו את הפלטפורמה שלכם</b> (20+ עוזרים, לחצו להרחבה)</summary>

| פלטפורמה | פקודת התקנה |
|----------|----------------|
| Claude Code (Linux/Mac) | `syag install` |
| Claude Code (Windows) | `syag install` (זיהוי אוטומטי) או `syag install --platform windows` |
| CodeBuddy | `syag install --platform codebuddy` |
| Codex | `syag install --platform codex` (הפעילו עם `$syag`) |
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
| Agent Skills (חוצה-מסגרות) | `syag install --platform agents` (כינוי `--platform skills`) |
| Kiro IDE/CLI | `syag kiro install` |
| Pi coding agent | `syag install --platform pi`, בתוספת `syag pi guard install` לשומר המקורי |
| Cursor | `syag cursor install` |
| Devin CLI | `syag devin install` |
| Google Antigravity | `syag antigravity install` |

משתמשי Codex זקוקים גם ל-`multi_agent = true` תחת `[features]` ב-`~/.codex/config.toml` לחילוץ מקבילי. CodeBuddy משתמש באותו כלי Agent ובאותו מנגנון hook של PreToolUse כמו Claude Code. Factory Droid משתמש בכלי `Task` לשיגור תת-סוכנים מקבילי. OpenClaw ו-Aider משתמשים בחילוץ עוקב (תמיכה בסוכנים מקביליים עדיין מוקדמת בפלטפורמות אלו). Trae משתמש בכלי Agent לשיגור תת-סוכנים מקבילי ו**אינו** תומך ב-hooks של `PreToolUse`, ולכן AGENTS.md הוא המנגנון התמידי.

`--platform agents` (כינוי `--platform skills`) מכוון למיקומי [Agent-Skills](https://github.com/anthropics/skills) הגנריים חוצי-המסגרות: ה-`~/.agents/skills/` הגלובלי למשתמש של המפרט (נקרא על ידי `npx skills` ומסגרות תואמות-מפרט) להתקנה גלובלית, ו-`./.agents/skills/` להתקנת פרויקט (`--project`). ה-`syag install` החשוף נשאר חד-פלטפורמי (Claude Code) בכוונה: השתמשו בפלטפורמה הנקובה `agents` כשאתם רוצים שהמיומנות תהיה ניתנת לגילוי על ידי כל מסגרת שקוראת את `.agents/skills`.

ל-Pi אין hook של `PreToolUse`, ולכן `syag pi guard install` רושם הרחבת Pi מקורית (באמצעות ה-`pi install <package directory>` של Pi עצמו) שמריצה את ה-`syag hook-guard` המותקן לפני קריאות `read`, `grep`, `find` וקריאות `bash` בסגנון חיפוש של Pi. החלטות גרף טרי/מיושן ושלילת הקריאה המאונדקסת פעם-אחת-לכל-סשן של `SYAG_HOOK_STRICT=1` מגיעות מאותה מדיניות, כך ש-Pi תואם להתנהגות ה-hook של Claude Code; ההנחיה מגיעה כהודעת היגוי `<system-reminder source="syag">`. הוא דורש Pi 0.58.4 או חדש יותר: גרסאות קודמות אפשרו להודעת היגוי לדלג על שאר אצווה של קריאות כלים מקבילות. החבילה נשלחת בתוך התקנת Syag, לכן התקינו את Syag באופן מתמשך (`uv tool install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` או `pipx install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"`, לא `uvx`), הפעילו מחדש את Pi לאחר התקנה או שדרוג, והסירו אותו עם `syag pi guard uninstall`. רק יעדי קבצים מקומיים נבדקים; ה-hook דורש את `syag` בערך `PATH` מוחלט מחוץ לפרויקט, מוגבל לקריאה של שתי שניות, 256 KiB-נכנס/64 KiB-יוצא, ונכשל באופן פתוח. אותה חבילה נטענת גם ב-[Oh My Pi](https://github.com/can1357/oh-my-pi): `omp plugin install "$(syag pi guard path)"`. הנתיב הרשום מכיל את גרסת Python ואת ה-venv, לכן הריצו שוב `syag pi guard install` לאחר שינוי של אחד מהם, והסירו את הערך הישן עם `pi remove <old path>`.

> Codex משתמש ב-`$syag` במקום `/syag`.

</details>

<details>
<summary><b>תוספות אופציונליות</b> (התקינו רק את מה שאתם צריכים)</summary>

| תוספת | מה זה מוסיף | התקנה |
|---|---|---|
| `pdf` | חילוץ PDF | `uv tool install "syag[pdf] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `office` | תמיכה ב-`.docx` וב-`.xlsx` | `uv tool install "syag[office] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `google` | רינדור Google Sheets | `uv tool install "syag[google] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `video` | תמלול וידאו/אודיו (faster-whisper + yt-dlp) | `uv tool install "syag[video] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `mcp` | שרת stdio של MCP | `uv tool install "syag[mcp] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `neo4j` | תמיכה בדחיפה ל-Neo4j | `uv tool install "syag[neo4j] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `falkordb` | תמיכה בדחיפה ל-FalkorDB | `uv tool install "syag[falkordb] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `svg` | ייצוא גרף SVG | `uv tool install "syag[svg] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `leiden` | זיהוי קהילות Leiden (graspologic ב-Python < 3.13; שרת עורפי מקורי ב-3.13+) | `uv tool install "syag[leiden] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `ollama` | הסקה מקומית של Ollama | `uv tool install "syag[ollama] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `openai` | ממשקי API של OpenAI / תואמי-OpenAI | `uv tool install "syag[openai] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `gemini` | API של Google Gemini | `uv tool install "syag[gemini] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `anthropic` | API של Anthropic Claude (`--backend claude`, משתמש ב-`ANTHROPIC_API_KEY`) | `uv tool install "syag[anthropic] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `bedrock` | AWS Bedrock (משתמש ב-IAM, ללא מפתח API) | `uv tool install "syag[bedrock] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `azure` | Azure OpenAI Service (`--backend azure`, משתמש ב-`AZURE_OPENAI_API_KEY` + `AZURE_OPENAI_ENDPOINT`) | `uv tool install "syag[openai] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `sql` | חילוץ סכמת SQL | `uv tool install "syag[sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `postgres` | אינטרוספקציה חיה של PostgreSQL (`--postgres DSN`) | `uv tool install "syag[postgres] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `dm` | חילוץ AST של BYOND DreamMaker `.dm`/`.dme` (עשוי לדרוש מהדר C + `python3-dev` אם אין wheel שתואם לפלטפורמה שלכם) | `uv tool install "syag[dm] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `terraform` | חילוץ AST של Terraform / HCL `.tf`/`.tfvars`/`.hcl` | `uv tool install "syag[terraform] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `pascal` | חילוץ AST של Pascal / Delphi `.pas`/`.dpr`/`.dpk`/`.inc` (קשתות `calls`/`inherits` מדויקות יותר; נסוג למחלץ regex בהיעדרו) | `uv tool install "syag[pascal] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `ocaml` | חילוץ AST של OCaml `.ml`/`.mli` | `uv tool install "syag[ocaml] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `commonlisp` | חילוץ AST של Common Lisp `.lisp`/`.cl`/`.lsp`/`.asd` | `uv tool install "syag[commonlisp] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `robot` | חילוץ של Robot Framework `.robot`/`.resource` (מערכות, מקרי בדיקה, מילות מפתח, קשתות של קריאת מילות מפתח וייבוא resource/library) | `uv tool install "syag[robot] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `chinese` | פילוח שאילתות בסינית (jieba) | `uv tool install "syag[chinese] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `all` | כל מה שלמעלה | `uv tool install "syag[all] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |

</details>

---

## גרמו לעוזר שלכם להשתמש תמיד בגרף

הריצו זאת פעם אחת בפרויקט שלכם לאחר בניית גרף:

הריצו `syag <platform> install` פעם אחת בפרויקט שלכם, לדוגמה `syag claude install` או `syag codex install` (או `syag install --platform <name>`).

זה כותב קובץ תצורה קטן שאומר לעוזר שלכם להיוועץ בגרף הידע לשאלות על בסיס הקוד, ומעדיף שאילתות ממוקדות כמו `syag query "<question>"` על פני קריאת הדוח המלא או ביצוע grep על קבצים גולמיים.

- **פלטפורמות hook** (Claude Code, Gemini CLI): hook נורה אוטומטית לפני קריאות כלים בסגנון חיפוש (וב-Claude Code, לפני קריאת קבצי מקור אחד-אחד באמצעות הכלים Read/Glob) ומכוון את העוזר שלכם לנתיב הגרף.
- **פלטפורמות קובץ-הנחיות** (Codex, OpenCode, Cursor, וכו'): קבצי הנחיות מתמשכים (`AGENTS.md`, `.cursor/rules/`, וכו') מספקים את אותה הנחיית תשאול-תחילה.

`GRAPH_REPORT.md` עדיין זמין לסקירת ארכיטקטורה רחבה.

אילו קבצים בדיוק כל פלטפורמה כותבת (ה-`CODEBUDDY.md` + hooks של `PreToolUse` של CodeBuddy, ה-`AGENTS.md` של Codex, תוסף ה-`.kilo` המקורי של Kilo, כלל ה-`alwaysApply` של Cursor, וכן הלאה) מכוסה ב-**[הגדרה תמידית](../USER_GUIDE.md)**.

כדי להסיר את syag מכל הפלטפורמות בבת אחת: `syag uninstall` (הוסיפו `--purge` כדי למחוק גם את `syag-out/`). או השתמשו בפקודה הספציפית לפלטפורמה (לדוגמה `syag claude uninstall`).

### מיומנויות CLI או הנחיות MCP?

ההנחיות המותקנות על ידי `syag install` ואלו המסופקות עם חיבור MCP של Syag מתארות דרכים שונות לתשאל גרף:

| הגדרה | הנחיה לשימוש | גישת תשאול |
|---|---|---|
| CLI מקומי ומיומנות עוזר מותקנת | הנחיות הפלטפורמה שנכתבו על ידי `syag install` | הריצו `syag query`, `syag path`, ו-`syag explain` מול הגרף המקומי (`syag-out/` כברירת מחדל). |
| שרת MCP מחובר של Syag | הנחיות החיבור והכלים המפורטים על ידי אותו שרת | קראו לכלי ה-MCP המפורטים מול הגרף שמוגש על ידי אותו חיבור. שמות הכלים והתיאורים מגיעים מהשרת. |

שתיהן מעודדות שאילתות גרף ממוקדות לפני חיפושי מקור רחבים. בחרו את ההנחיות שתואמות לכלים שהעוזר שלכם יכול לגשת אליהם בפועל; אף בלוק אינו קובע כלל קדימות אוניברסלי לקבצי ההנחיות של העוזר שלכם. אם אתם משתמשים בשתי האינטגרציות, זהו איזה גרף כל אחת מתשאלת ובחרו נתיב תשאול ראשי במקום להעתיק שני בלוקי הנחיות ללא תנאי ל-`AGENTS.md`.

`syag install` מתקין את האינטגרציה המקומית של העוזר; הוא אינו יוצר חיבור MCP. לקוח MCP אינו צריך להריץ שאילתות CLI מקומיות כדי להשתמש בשרת המחובר שלו. שרת מתארח מקומית עדיין צריך התקנת Syag וגרף משלו, בעוד שחיבור מתארח עשוי להגיש גרף שאינו קיים בספריית העבודה של הלקוח. אם הכלים הצפויים חסרים, בדקו את התקנת ה-CLI הרלוונטית או את חיבור ה-MCP במקום להתייחס להנחיות של ההגדרה האחרת כבנות-החלפה.

---

## חברו את הסוכן שלכם דרך MCP

Install the local MCP extra from the official source. Configure the client with the absolute path to the installed `syag-mcp` executable and `--graph /absolute/project/syag-out/graph.json`. No hosted account is required. For OpenCode 2.x, see the [release notes](https://github.com/TheHalfMoon/Syag/releases/tag/v0.1.0) and the local guide.

| כלי | מה הוא עושה |
|---|---|
| `query_graph` | שאלו שאלה בשפה טבעית וקבלו בחזרה את תת-הגרף הרלוונטי |
| `shortest_path` | עקבו אחר הדרך שבה שני צמתים מתחברים |
| `get_node` / `get_neighbors` | חפשו צומת ואת מה שהוא נוגע בו |
| `get_community` / `god_nodes` | אשכולות שזוהו והמרכזים המחוברים ביותר |
| `get_section` | קראו אזור מתויג של הגרף |
| `graph_stats` | הגודל, השפות, ופירוט הקשתות של הגרף |

השרת גם חושף כלי בקשות משיכה (`list_prs`, `get_pr_impact`, `triage_prs`) כדי שהסוכן שלכם יוכל לסקור בקשות משיכה עם הקשר הגרף.

---

## מה יש בדוח

`GRAPH_REPORT.md` מסכם את הרכיבים המחוברים ביותר, תת-המערכות, והנתיבים המרכזיים לסקירת ארכיטקטורה רחבה. איך הגרף נבנה ומה הוא מכיל: **[איך syag עובד](../USER_GUIDE.md)**.

---

## אילו קבצים הוא מטפל בהם: ~40 languages

syag מנתח ~40 שפות תכנות מקומית עם tree-sitter AST, וממפה מסמכים, PDFs, תמונות, ואודיו/וידאו דרך מעבר סמנטי אופציונלי. רשימה מלאה: **[קלטים נתמכים](../USER_GUIDE.md)**.

---

## פקודות נפוצות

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

ראו את [תיעוד הפקודות המלא](#full-command-reference) למטה.

---

## התעלמות מקבצים

syag מכבד את `.gitignore` ותומך בדפוסי `--exclude` וב-`.syagignore` של הפרויקט. פרטים: **[תצורה](../USER_GUIDE.md)**.

## תצורת פרויקט

צרו `.syagrc` בשורש הסריקה עבור הגדרות ששייכות לפרויקט ולא להרצה אחת. `key=value` אחד בכל שורה; שורות שמתחילות ב-`#` הן הערות.

**סיומות דו-משמעיות.** חלק מהסיומות מציינות שפות שונות בפרויקטים שונים: `.inc` הוא PHP ב-pfSense, Pascal בעץ Delphi, SQL או אסמבלי במקומות אחרים; `.h` הוא C או C++; `.m` הוא Objective-C או MATLAB. syag חייב לבחור ברירת מחדל גלובלית אחת, וכשהוא בוחר לא נכון הקובץ אינו נכשל: הוא מנותח כשפה הלא נכונה ומניב קומץ צמתים מקריים, כך שהגרף נראה מאוכלס בעוד שהסמלים האמיתיים חסרים. הצהירו מה הסיומת מציינת במאגר שלכם:

```
# .syagrc
# A language name:
language.inc=php
# Or an extension syag already knows:
language.tpl=.ts
# Baked into the git hooks (see Team setup):
viz_node_limit=0
```

ההצהרה זורמת דרך סיווג, בחירת מחלץ, דקדוק ופתרון, ייבואים, `syag watch`, ומטמון ה-AST (קובץ שנותח מחדש תחת שפה אחרת לעולם לא עושה שימוש חוזר בערך הישן), ואותו `.syagrc` נקרא על ידי `extract`, `update`, ה-hooks, שרת ה-MCP, ומיומנות ה-`/syag`. שגיאת הקלדה מדווחת פעם אחת ב-stderr והסריקה ממשיכה עם ברירות המחדל. איך הצהרות מתקשרות עם מטמון, בנייה מחדש מצטברת, ופתרון ייבוא: **[תצורה](../USER_GUIDE.md)**.

---

## הגדרת צוות

בצעו commit או שתפו את הגרף כך שכל הצוות שלכם מתשאל את אותו הקשר, וסקרו pull requests עם הקשר גרף. ראו **[שתפו הקשר עם הצוות שלכם](../USER_GUIDE.md)** ו-**[סקרו pull requests](../USER_GUIDE.md)**.

---

## שימוש ישיר בגרף

מעבר לעוזר ה-AI שלכם, תשאלו את `graph.json` ישירות מה-CLI עם `syag query`, `syag path`, ו-`syag explain`. שם שתואם למספר צמתים נדחה עם רשימת המועמדים במקום לנחש. סקריפטים יכולים לקרוא את התוצאה מקוד היציאה: `0` תשובה, `3` שם דו-משמעי, `4` אין צומת תואם. ראו **[שאלו שאלות גרף טובות יותר](../USER_GUIDE.md)** ואת **[תיעוד התשאול](../USER_GUIDE.md)**.

---

## משתני סביבה

שרתים עורפיים, מפתחות API, התנהגות hook, וכוונון נשלטים על ידי משתני סביבה. טבלה מלאה: **[תצורה](../USER_GUIDE.md)**.

---

## פרטיות

- **קבצי קוד**: מעובדים מקומית באמצעות tree-sitter. שום דבר לא עוזב את המכונה שלכם. קורפוס של קוד בלבד אינו דורש מפתח API: `syag extract` רץ לגמרי לא מקוון. במאגר מעורב, הוסיפו `--code-only` כדי לאנדקס רק את הקוד ולדלג על המסמכים/PDFs/תמונות שאחרת היו דורשים LLM.
- **וידאו / אודיו**: מתומללים מקומית עם faster-whisper. שום דבר לא עוזב את המכונה שלכם.
- **מסמכים, PDFs, תמונות**: נשלחים לעוזר ה-AI שלכם לחילוץ סמנטי (באמצעות מיומנות ה-`/syag`, בשימוש בכל מודל שסשן ה-IDE שלכם מריץ). `syag extract` ללא ממשק דורש `GEMINI_API_KEY` / `GOOGLE_API_KEY` (Gemini), `MOONSHOT_API_KEY` (Kimi), `ANTHROPIC_API_KEY` (Claude), `OPENAI_API_KEY` (OpenAI), `DEEPSEEK_API_KEY` (DeepSeek), מופע Ollama פעיל (`OLLAMA_BASE_URL`), אישורי AWS דרך שרשרת הספקים הסטנדרטית (Bedrock, ללא צורך במפתח API, משתמש ב-IAM), או את הקובץ הבינארי של ה-CLI `claude` (Claude Code, ללא צורך במפתח API, משתמש במנוי Claude שלכם). הדגל `--dedup-llm` משתמש באותו מפתח.
- **מיקום נתונים**: `syag extract` מזהה אוטומטית באיזה ספק להשתמש בהתבסס על איזה מפתח API מוגדר (עדיפות: Gemini → Kimi → Claude → OpenAI → DeepSeek → Azure → Bedrock → Ollama). עבור קוד עם דרישות מיקום נתונים, השתמשו ב-`--backend ollama` (מקומי לחלוטין) או העבירו דגל `--backend` מפורש. Kimi (`MOONSHOT_API_KEY`) מנתב לשרתי Moonshot AI בסין.
- **ללא טלמטריה**, ללא מעקב שימוש, ללא אנליטיקה.
- **רישום שאילתות**: כל קריאת `syag query`, `syag path`, `syag explain`, וקריאת `query_graph` של MCP נרשמת ל-`~/.cache/syag-queries.log` בפורמט JSON Lines (חותמת זמן, שאלה, קורפוס, צמתים שהוחזרו, משך). תגובות תת-גרף מלאות **אינן** נשמרות כברירת מחדל. הגדירו `SYAG_QUERY_LOG_DISABLE=1` כדי לבטל הסכמה, או `SYAG_QUERY_LOG=/dev/null` כדי להשתיק בלי להשבית את נתיב הקוד.

---

## פתרון תקלות

בעיות התקנה וחילוץ נפוצות והתיקונים שלהן: **[פתרון תקלות](../USER_GUIDE.md)**.

---

## תיעוד פקודות מלא

כל פקודה ודגל, עם דוגמאות: **[תיעוד CLI](../USER_GUIDE.md)**.

---

## Reference additions

See [the full technical reference](../REFERENCE.md) for additional labeling limits, query configuration, the latest CLI options and examples. Hosted features are outside the local release. The original translated technical material is adapted from the licensed donor; native-language review is pending. The bare install command defaults to Claude Code; select your platform explicitly. Set SYAG_BACKEND=none for deterministic code-only use, because a backend can be auto-detected. Prefer the local guide for the current tested workflow.
