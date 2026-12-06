# Syag — Tezkor boshlash

Syag mahalliy manba kodi va hujjatlarni dasturchilar hamda kodlash yordamchilari uchun qidiriladigan bilim grafigiga aylantiradi.

## O‘rnatish

Git va uv ni o‘rnating. Paket hali PyPI da e’lon qilinmagan; rasmiy manbadan foydalaning.

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"
syag --help
~~~

## Mahalliy tahlil

Loyiha papkasida backend qiymatini none qilib belgilang. Kod tahlili uchun model yoki pulli API kerak emas.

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

## Qidiruv va integratsiya

Funksiya nomlarini loyihangizdagi nomlar bilan almashtiring va faqat kerakli integratsiyani tanlang. Natijalarni tekshiring.

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## Batafsil

Hujjatlar uchun mahalliy Ollama sozlanishi mumkin. To‘liq qo‘llanma MCP, eksport, yangilanish va maxfiylikni qamrab oladi. Veb-sayt va joylashtirilgan xizmat hali kiritilmagan.

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)

---

## U nima qiladi

Qutidan chiqib nima olasiz:

| Imkoniyat | Nima olasiz |
|---|---|
| **Eng ko'p bog'langan komponentlar** | Hamma narsa ular orqali oqadigan tushunchalar — grafning markazlari (shuningdek *god nodes* deb ataladi) |
| **Quyi tizimlar** | Graf uyg'un guruhlarga bo'lingan (Leiden *communities*), har biri LLM-siz yorliq bilan |
| **Fayllararo bog'lanishlar** | `calls` / `imports` / `inherits` / `mixes_in` ~40 tilda tree-sitter AST orqali aniqlanadi |
| **Query, path, explain** | Savol bering, ikki narsa o'rtasidagi yo'lni kuzating yoki bitta tushunchani tushuntiring, barchasi `graph.json` ga nisbatan |
| **Asos + hujjat havolalari** | `# NOTE:` / `# WHY:` izohlari va ADR/RFC iqtiboslari kodga bog'langan birinchi darajali tugunlarga aylanadi |
| **Koddan tashqari** | Hujjatlar, PDF-lar, rasmlar va video/audio, barchasi bir xil grafga xaritalanadi |
| **Avval lokal** | Kod lokal tarzda tree-sitter bilan tahlil qilinadi (LLM yo'q, hech narsa qurilmangizdan chiqmaydi); faqat hujjatlar/media ustidagi semantik o'tish backendga murojaat qiladi, va faqat siz uni sozlasangiz |

---

## Qachon Syag ga murojaat qilish kerak

Kod bazasini shunchaki o'qib chiqish emas, balki tushunish kerak bo'lganda grafga murojaat qiling:

| Vaziyat | Syag dan nima so'rash kerak |
|---|---|
| Notanish loyihaga qo'shilish | "Asosiy komponentlar qanday bog'lanishini tushuntir." |
| Umumiy komponentni o'zgartirish | "Uning chaqiruvchilari va bog'liqliklarini kuzat." |
| Xatoni tekshirish | "Ushbu so'nggi nuqta va saqlash o'rtasidagi yo'lni ko'rsat." |
| Oldingi ishga qaytish | "Tegishli dizayn qarorlari va eslatmalarni top." |

---

## Dastlabki talablar

| Talab | Minimum | Tekshirish | O'rnatish |
|---|---|---|---|
| Python | 3.11.5–3.14 | `python --version` | [python.org](https://www.python.org/downloads/) |
| uv *(tavsiya etiladi)* | istalgan | `uv --version` | `curl -LsSf https://astral.sh/uv/install.sh \| sh` |
| pipx *(muqobil)* | istalgan | `pipx --version` | `pip install pipx` |

**macOS tezkor o'rnatish (Homebrew):**
```bash
brew install python@3.12 uv
```

**Windows tezkor o'rnatish:**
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

Keyin `syag install` ni bir marta ishga tushiring. U qaysi yordamchini ishlatishingizni aniqlaydi va mahoratni ro'yxatdan o'tkazadi, shunday qilib har bir yordamchi uchun alohida sozlash kerak emas. AI yordamchingizni oching va `/syag .` deb yozing.

Yordamchi mahoratini foydalanuvchi profilingiz o'rniga joriy repozitoriyga
o'rnatish uchun `--project` ni qo'shing:

```bash
syag install --project
syag install --project --platform codex
```

Loyiha doirasidagi o'rnatishlar joriy katalog ostiga yoziladi, masalan
`.claude/skills/syag/SKILL.md` yoki `.agents/skills/syag/SKILL.md` (shuningdek
mahorat talab bo'yicha yuklaydigan `references/` yon fayli), va
kommit qilinishi mumkin bo'lgan fayllar uchun `git add` maslahatini chop etadi.
Loyiha doirasidagi o'rnatishlarni qo'llab-quvvatlaydigan har bir platforma buyruqlari xuddi shu bayroqni qabul qiladi,
masalan `syag claude install --project` yoki `syag codex install --project`.

> [!TIP]
> `command not found`, Mac/Windows dagi `pip` muammosi, PowerShell tirnoqlari, `uvx` ishlatilishi, git-hook PATH g'alatiliklari yoki qat'iy rejimga duch keldingizmi? **[O'rnatish](../USER_GUIDE.md)** va **[Muammolarni bartaraf etish](../USER_GUIDE.md)** ga qarang.

<details>
<summary><b>Platformangizni tanlang</b> (20+ yordamchi, kengaytirish uchun bosing)</summary>

| Platforma | O'rnatish buyrug'i |
|----------|----------------|
| Claude Code (Linux/Mac) | `syag install` |
| Claude Code (Windows) | `syag install` (avtomatik aniqlanadi) yoki `syag install --platform windows` |
| CodeBuddy | `syag install --platform codebuddy` |
| Codex | `syag install --platform codex` (`$syag` bilan chaqiring) |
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
| Agent Skills (freymvorklararo) | `syag install --platform agents` (taxallus `--platform skills`) |
| Kiro IDE/CLI | `syag kiro install` |
| Pi kod agenti | `syag install --platform pi`, shuningdek mahalliy himoyachi uchun `syag pi guard install` |
| Cursor | `syag cursor install` |
| Devin CLI | `syag devin install` |
| Google Antigravity | `syag antigravity install` |

Codex foydalanuvchilariga parallel ekstraktsiya uchun `~/.codex/config.toml` dagi `[features]` ostida `multi_agent = true` ham kerak. CodeBuddy Claude Code bilan bir xil Agent vositasi va PreToolUse hook mexanizmidan foydalanadi. Factory Droid parallel subagent jo'natish uchun `Task` vositasidan foydalanadi. OpenClaw va Aider ketma-ket ekstraktsiyadan foydalanadi (parallel agent qo'llab-quvvatlashi ushbu platformalarda hali boshlang'ich bosqichda). Trae parallel subagent jo'natish uchun Agent vositasidan foydalanadi va `PreToolUse` hooklarini qo'llab-quvvatla**maydi**, shuning uchun AGENTS.md doimiy yoniq mexanizmdir.

`--platform agents` (taxallus `--platform skills`) umumiy freymvorklararo [Agent-Skills](https://github.com/anthropics/skills) joylashuvlariga mo'ljallangan: global o'rnatish uchun spetsifikatsiyaning foydalanuvchi-global `~/.agents/skills/` (uni `npx skills` va spetsifikatsiyaga mos freymvorklar o'qiydi), va loyiha (`--project`) o'rnatishi uchun `./.agents/skills/`. Yalang'och `syag install` dizayn bo'yicha bitta platformali (Claude Code) bo'lib qoladi: mahoratning `.agents/skills` ni o'qiydigan istalgan freymvork tomonidan topilishini xohlasangiz, nomlangan `agents` platformasidan foydalaning.

Pi da `PreToolUse` hook yo'q, shuning uchun `syag pi guard install` mahalliy Pi kengaytmasini ro'yxatdan o'tkazadi (Pi ning o'z `pi install <package directory>` orqali), u Pi ning `read`, `grep`, `find` va qidiruv uslubidagi `bash` chaqiruvlaridan oldin o'rnatilgan `syag hook-guard` ni ishga tushiradi. Yangi/eskirgan graf qarorlari va `SYAG_HOOK_STRICT=1` ning har sessiyada bir marta indekslangan-o'qishni rad etishi xuddi shu siyosatdan kelib chiqadi, shuning uchun Pi Claude Code ning hook xatti-harakatiga mos keladi; ko'rsatma `<system-reminder source="syag">` boshqaruvchi xabari sifatida keladi. Unga Pi 0.58.4 yoki undan yangiroq kerak: oldingi versiyalar boshqaruvchi xabarga parallel vosita-chaqiruv to'plamining qolgan qismini o'tkazib yuborishga ruxsat beradi. Paket Syag o'rnatmasi ichida yetkaziladi, shuning uchun Syag ni doimiy o'rnating (`uv tool install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` yoki `pipx install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"`, `uvx` emas), o'rnatgandan yoki yangilagandan keyin Pi ni qayta ishga tushiring va uni `syag pi guard uninstall` bilan olib tashlang. Faqat mahalliy fayl maqsadlari tekshiriladi; hookga loyihadan tashqaridagi mutlaq `PATH` yozuvida `syag` kerak, u ikki soniyalik, 256 KiB-kirish/64 KiB-chiqish chaqiruvi bilan chegaralangan va ochiq holda ishdan chiqadi. Xuddi shu paket [Oh My Pi](https://github.com/can1357/oh-my-pi) da ham yuklanadi: `omp plugin install "$(syag pi guard path)"`. Ro'yxatdan o'tgan yo'l Python versiyasi va venv ni o'z ichiga oladi, shuning uchun ularning birortasini o'zgartirgandan keyin `syag pi guard install` ni qayta ishga tushiring va eski yozuvni `pi remove <old path>` bilan olib tashlang.

> Codex `/syag` o'rniga `$syag` dan foydalanadi.

</details>

<details>
<summary><b>Ixtiyoriy qo'shimchalar</b> (faqat kerakligini o'rnating)</summary>

| Qo'shimcha | Nima qo'shadi | O'rnatish |
|---|---|---|
| `pdf` | PDF ekstraktsiyasi | `uv tool install "syag[pdf] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `office` | `.docx` va `.xlsx` qo'llab-quvvatlash | `uv tool install "syag[office] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `google` | Google Sheets renderlash | `uv tool install "syag[google] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `video` | Video/audio transkripsiyasi (faster-whisper + yt-dlp) | `uv tool install "syag[video] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `mcp` | MCP stdio serveri | `uv tool install "syag[mcp] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `neo4j` | Neo4j push qo'llab-quvvatlash | `uv tool install "syag[neo4j] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `falkordb` | FalkorDB push qo'llab-quvvatlash | `uv tool install "syag[falkordb] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `svg` | SVG graf eksporti | `uv tool install "syag[svg] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `leiden` | Leiden jamoa aniqlash (Python < 3.13 da graspologic; 3.13+ da mahalliy backend) | `uv tool install "syag[leiden] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `ollama` | Ollama mahalliy inferens | `uv tool install "syag[ollama] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `openai` | OpenAI / OpenAI-mos API-lar | `uv tool install "syag[openai] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `gemini` | Google Gemini API | `uv tool install "syag[gemini] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `anthropic` | Anthropic Claude API (`--backend claude`, `ANTHROPIC_API_KEY` dan foydalanadi) | `uv tool install "syag[anthropic] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `bedrock` | AWS Bedrock (IAM dan foydalanadi, API kaliti yo'q) | `uv tool install "syag[bedrock] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `azure` | Azure OpenAI Service (`--backend azure`, `AZURE_OPENAI_API_KEY` + `AZURE_OPENAI_ENDPOINT` dan foydalanadi) | `uv tool install "syag[openai] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `sql` | SQL sxema ekstraktsiyasi | `uv tool install "syag[sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `postgres` | Jonli PostgreSQL introspeksiyasi (`--postgres DSN`) | `uv tool install "syag[postgres] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `dm` | BYOND DreamMaker `.dm`/`.dme` AST ekstraktsiyasi (platformangizga mos wheel bo'lmasa C kompilyatori + `python3-dev` kerak bo'lishi mumkin) | `uv tool install "syag[dm] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `terraform` | Terraform / HCL `.tf`/`.tfvars`/`.hcl` AST ekstraktsiyasi | `uv tool install "syag[terraform] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `pascal` | Pascal / Delphi `.pas`/`.dpr`/`.dpk`/`.inc` AST ekstraktsiyasi (aniqroq `calls`/`inherits` qirralari; mavjud bo'lmasa regex ekstraktoriga qaytadi) | `uv tool install "syag[pascal] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `ocaml` | OCaml `.ml`/`.mli` AST ekstraktsiyasi | `uv tool install "syag[ocaml] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `commonlisp` | Common Lisp `.lisp`/`.cl`/`.lsp`/`.asd` AST ekstraktsiyasi | `uv tool install "syag[commonlisp] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `robot` | Robot Framework `.robot`/`.resource` ekstraktsiyasi (to'plamlar, test holatlari, kalit so'zlar, kalit-so'z chaqiruvi va resource/library import qirralari) | `uv tool install "syag[robot] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `chinese` | Xitoycha so'rov segmentatsiyasi (jieba) | `uv tool install "syag[chinese] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `all` | Yuqoridagilarning barchasi | `uv tool install "syag[all] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |

</details>

---

## Yordamchingiz grafdan doimo foydalanishini ta'minlang

Graf qurgandan keyin loyihangizda buni bir marta ishga tushiring:

Loyihangizda `syag <platform> install` ni bir marta ishga tushiring, masalan `syag claude install` yoki `syag codex install` (yoki `syag install --platform <name>`).

Bu yordamchingizga kod bazasi savollari uchun bilim grafiga murojaat qilishni aytadigan kichik konfiguratsiya faylini yozadi, to'liq hisobotni o'qish yoki xom fayllarni grep qilishdan ko'ra `syag query "<question>"` kabi chegaralangan so'rovlarni afzal ko'radi.

- **Hook platformalari** (Claude Code, Gemini CLI): hook qidiruv uslubidagi vosita chaqiruvlaridan oldin (va Claude Code da, Read/Glob vositalari orqali manba fayllarni birma-bir o'qishdan oldin) avtomatik ishga tushadi va yordamchingizni graf yo'liga undaydi.
- **Ko'rsatma-fayl platformalari** (Codex, OpenCode, Cursor va boshqalar): doimiy ko'rsatma fayllari (`AGENTS.md`, `.cursor/rules/` va boshqalar) xuddi shu avval-so'rov ko'rsatmasini beradi.

`GRAPH_REPORT.md` keng arxitektura ko'rib chiqish uchun hamon mavjud.

Har bir platforma aynan qaysi fayllarni yozishi (CodeBuddy ning `CODEBUDDY.md` + `PreToolUse` hooklari, Codex ning `AGENTS.md`, Kilo ning mahalliy `.kilo` plagini, Cursor ning `alwaysApply` qoidasi va hokazo) **[Doimiy yoniq sozlash](../USER_GUIDE.md)** da yoritilgan.

syag ni barcha platformalardan bir vaqtning o'zida olib tashlash uchun: `syag uninstall` (`syag-out/` ni ham o'chirish uchun `--purge` qo'shing). Yoki har bir platforma buyrug'idan foydalaning (masalan `syag claude uninstall`).

### CLI mahoratlari yoki MCP ko'rsatmalari?

`syag install` tomonidan o'rnatilgan ko'rsatmalar va Syag MCP ulanishi bilan taqdim etilganlar grafni so'rov qilishning turli usullarini tasvirlaydi:

| Sozlash | Foydalanish ko'rsatmasi | So'rov kirishi |
|---|---|---|
| Mahalliy CLI va o'rnatilgan yordamchi mahorati | `syag install` tomonidan yozilgan platforma ko'rsatmalari | Mahalliy grafga (sukut bo'yicha `syag-out/`) nisbatan `syag query`, `syag path` va `syag explain` ni ishga tushiring. |
| Ulangan Syag MCP serveri | Ulanishning ko'rsatmalari va o'sha server sanab o'tgan vositalar | O'sha ulanish xizmat qiladigan grafga nisbatan sanab o'tilgan MCP vositalarini chaqiring. Vosita nomlari va tavsiflari serverdan keladi. |

Ikkalasi ham keng manba qidiruvlaridan oldin chegaralangan graf so'rovlarini rag'batlantiradi. Yordamchingiz haqiqatan ham kira oladigan vositalarga mos keladigan ko'rsatmalarni tanlang; birorta blok ham yordamchingizning ko'rsatma fayllari uchun universal ustunlik qoidasini o'rnatmaydi. Agar ikkala integratsiyadan foydalansangiz, har biri qaysi grafni so'rov qilishini aniqlang va `AGENTS.md` ga ikkita shartsiz ko'rsatma blokini nusxalash o'rniga asosiy so'rov yo'lini tanlang.

`syag install` mahalliy yordamchi integratsiyasini o'rnatadi; u MCP ulanishini o'rnatmaydi. MCP mijozi ulangan serveridan foydalanish uchun mahalliy CLI so'rovlarini ishga tushirishi shart emas. Mahalliy joylashtirilgan server hamon o'z Syag o'rnatmasi va grafiga muhtoj, holbuki joylashtirilgan ulanish mijozning ish katalogida mavjud bo'lmagan grafga xizmat qilishi mumkin. Kutilgan vositalar yo'q bo'lsa, boshqa sozlashning ko'rsatmalarini o'zaro almashtiriladigan deb hisoblash o'rniga tegishli CLI o'rnatmasi yoki MCP ulanishini tekshiring.

---

## Agentingizni MCP orqali ulang

Install the local MCP extra from the official source. Configure the client with the absolute path to the installed `syag-mcp` executable and `--graph /absolute/project/syag-out/graph.json`. No hosted account is required. For OpenCode 2.x, see the [release notes](https://github.com/TheHalfMoon/Syag/releases/tag/v0.1.0) and the local guide.

| Vosita | U nima qiladi |
|---|---|
| `query_graph` | Tabiiy tilda savol bering va tegishli subgrafni qaytarib oling |
| `shortest_path` | Ikki tugun qanday bog'lanishini kuzating |
| `get_node` / `get_neighbors` | Tugunni va u nimaga tegishini qidiring |
| `get_community` / `god_nodes` | Aniqlangan klasterlar va eng ko'p bog'langan markazlar |
| `get_section` | Grafning belgilangan hududini o'qing |
| `graph_stats` | Grafning hajmi, tillari va qirralar taqsimoti |

Server shuningdek pull so'rovi vositalarini (`list_prs`, `get_pr_impact`, `triage_prs`) taqdim etadi, shunda agentingiz pull so'rovlarini graf konteksti bilan ko'rib chiqishi mumkin.

---

## Hisobotda nima bor

`GRAPH_REPORT.md` keng arxitektura ko'rib chiqish uchun eng ko'p bog'langan komponentlar, quyi tizimlar va asosiy yo'llarni jamlaydi. Graf qanday quriladi va u nimani o'z ichiga oladi: **[syag qanday ishlaydi](../USER_GUIDE.md)**.

---

## U qanday fayllarni ishlaydi: ~40 languages

syag ~40 dasturlash tilini tree-sitter AST bilan lokal tarzda tahlil qiladi va hujjatlar, PDF-lar, rasmlar hamda audio/video ni ixtiyoriy semantik o'tish orqali xaritalaydi. To'liq ro'yxat: **[Qo'llab-quvvatlanadigan kirishlar](../USER_GUIDE.md)**.

---

## Keng tarqalgan buyruqlar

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

Quyida [to'liq buyruqlar ma'lumotnomasi](#full-command-reference) ga qarang.

---

## Fayllarni e'tiborsiz qoldirish

syag `.gitignore` ni hurmat qiladi va `--exclude` namunalari hamda loyiha `.syagignore` ni qo'llab-quvvatlaydi. Tafsilotlar: **[Konfiguratsiya](../USER_GUIDE.md)**.

## Loyiha konfiguratsiyasi

Bitta ishga emas, balki loyihaga tegishli sozlamalar uchun skanerlash ildizida `.syagrc` yarating. Har bir qatorda bitta `key=value`; `#` bilan boshlanadigan qatorlar izohlardir.

**Noaniq kengaytmalar.** Ba'zi kengaytmalar turli loyihalarda turli tillarni anglatadi: `.inc` pfSense da PHP, Delphi daraxtida Pascal, boshqa joylarda SQL yoki assembly; `.h` C yoki C++; `.m` Objective-C yoki MATLAB. syag bitta global sukut tanlashi kerak, va u noto'g'ri tanlasa fayl muvaffaqiyatsizlikka uchramaydi: u noto'g'ri til sifatida tahlil qilinadi va bir hovuch tasodifiy tugunlar beradi, shunday qilib graf to'ldirilgandek ko'rinadi, holbuki haqiqiy belgilar yo'q. Kengaytma repongizda nimani anglatishini e'lon qiling:

```
# .syagrc
# A language name:
language.inc=php
# Or an extension syag already knows:
language.tpl=.ts
# Baked into the git hooks (see Team setup):
viz_node_limit=0
```

E'lon tasniflash, ekstraktor tanlash, grammatika va aniqlash, importlar, `syag watch` va AST keshi orqali oqadi (boshqa til ostida qayta tahlil qilingan fayl eski yozuvni hech qachon qayta ishlatmaydi), va xuddi shu `.syagrc` ni `extract`, `update`, hooklar, MCP serveri va `/syag` mahorati o'qiydi. Terish xatosi stderr da bir marta xabar qilinadi va skanerlash sukutlar bilan davom etadi. E'lonlar keshlash, inkremental qayta qurishlar va import aniqlash bilan qanday o'zaro ta'sir qilishi: **[Konfiguratsiya](../USER_GUIDE.md)**.

---

## Jamoa sozlash

Grafni kommit qiling yoki ulashing, shunda butun jamoangiz bir xil kontekstni so'rov qiladi, va pull requestlarni graf konteksti bilan ko'rib chiqing. **[Jamoangiz bilan kontekstni ulashing](../USER_GUIDE.md)** va **[Pull requestlarni ko'rib chiqing](../USER_GUIDE.md)** ga qarang.

---

## Grafdan to'g'ridan-to'g'ri foydalanish

AI yordamchingizdan tashqari, `graph.json` ni CLI dan to'g'ridan-to'g'ri `syag query`, `syag path` va `syag explain` bilan so'rov qiling. Bir nechta tugunga mos keladigan nom taxmin qilinmasdan nomzodlar ro'yxati bilan rad etiladi. Skriptlar natijani chiqish kodidan o'qiy oladi: `0` javob, `3` noaniq nom, `4` mos keladigan tugun yo'q. **[Yaxshiroq graf savollari bering](../USER_GUIDE.md)** va **[so'rov ma'lumotnomasi](../USER_GUIDE.md)** ga qarang.

---

## Muhit o'zgaruvchilari

Backendlar, API kalitlari, hook xatti-harakati va sozlash muhit o'zgaruvchilari bilan boshqariladi. To'liq jadval: **[Konfiguratsiya](../USER_GUIDE.md)**.

---

## Maxfiylik

- **Kod fayllari**: tree-sitter orqali lokal tarzda ishlanadi. Hech narsa qurilmangizdan chiqmaydi. Faqat kodli korpus API kalitini talab qilmaydi: `syag extract` to'liq oflayn ishlaydi. Aralash repoda, faqat kodni indekslash va aks holda LLM talab qiladigan hujjatlar/PDF-lar/rasmlarni o'tkazib yuborish uchun `--code-only` qo'shing.
- **Video / audio**: faster-whisper bilan lokal tarzda transkripsiya qilinadi. Hech narsa qurilmangizdan chiqmaydi.
- **Hujjatlar, PDF-lar, rasmlar**: semantik ekstraktsiya uchun AI yordamchingizga yuboriladi (`/syag` mahorati orqali, IDE sessiyangiz ishlatadigan har qanday modeldan foydalanib). Headless `syag extract` `GEMINI_API_KEY` / `GOOGLE_API_KEY` (Gemini), `MOONSHOT_API_KEY` (Kimi), `ANTHROPIC_API_KEY` (Claude), `OPENAI_API_KEY` (OpenAI), `DEEPSEEK_API_KEY` (DeepSeek), ishlab turgan Ollama namunasi (`OLLAMA_BASE_URL`), standart provayder zanjiri orqali AWS hisob ma'lumotlari (Bedrock - API kaliti kerak emas, IAM dan foydalanadi) yoki `claude` CLI ikkilik faylini (Claude Code - API kaliti kerak emas, Claude obunangizdan foydalanadi) talab qiladi. `--dedup-llm` bayrog'i xuddi shu kalitdan foydalanadi.
- **Ma'lumotlar rezidentligi**: `syag extract` qaysi API kaliti o'rnatilganiga qarab qaysi provayderdan foydalanishni avtomatik aniqlaydi (ustuvorlik: Gemini → Kimi → Claude → OpenAI → DeepSeek → Azure → Bedrock → Ollama). Ma'lumotlar rezidentligi talablari bo'lgan kod uchun `--backend ollama` (to'liq lokal) dan foydalaning yoki aniq `--backend` bayrog'ini uzating. Kimi (`MOONSHOT_API_KEY`) Xitoydagi Moonshot AI serverlariga yo'naltiradi.
- **Telemetriya yo'q**, foydalanishni kuzatish yo'q, analitika yo'q.
- **So'rovni jurnalga yozish**: har bir `syag query`, `syag path`, `syag explain` va MCP `query_graph` chaqiruvi `~/.cache/syag-queries.log` ga JSON Lines formatida yoziladi (vaqt belgisi, savol, korpus, qaytarilgan tugunlar, davomiyligi). To'liq subgraf javoblari sukut bo'yicha saqlan**maydi**. Voz kechish uchun `SYAG_QUERY_LOG_DISABLE=1` ni o'rnating yoki kod yo'lini o'chirmasdan jim qilish uchun `SYAG_QUERY_LOG=/dev/null`.

---

## Muammolarni bartaraf etish

Keng tarqalgan o'rnatish va ekstraktsiya muammolari hamda ularning yechimlari: **[Muammolarni bartaraf etish](../USER_GUIDE.md)**.

---

## To'liq buyruqlar ma'lumotnomasi

Har bir buyruq va bayroq, misollar bilan: **[CLI ma'lumotnomasi](../USER_GUIDE.md)**.

---

## Reference additions

See [the full technical reference](../REFERENCE.md) for additional labeling limits, query configuration, the latest CLI options and examples. Hosted features are outside the local release. The original translated technical material is adapted from the licensed donor; native-language review is pending. The bare install command defaults to Claude Code; select your platform explicitly. Set SYAG_BACKEND=none for deterministic code-only use, because a backend can be auto-detected. Prefer the local guide for the current tested workflow.
