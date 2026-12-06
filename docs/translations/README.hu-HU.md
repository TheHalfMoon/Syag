# Syag — Gyors kezdés

A Syag a helyi forráskódot és dokumentumokat kereshető tudásgráffá alakítja a fejlesztők és kódoló asszisztensek számára.

## Telepítés

Telepítse a Git és uv eszközöket. A csomag még nincs közzétéve a PyPI-n; használja a hivatalos forrást.

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"
syag --help
~~~

## Helyi elemzés

A projektmappában állítsa a backend értékét none-ra. A kódelemzéshez így nem szükséges modell vagy fizetős API.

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

## Keresés és integráció

Cserélje a függvényneveket a projektben szereplő nevekre, és csak a szükséges integrációt válassza. Ellenőrizze az eredményeket.

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## További információ

Dokumentumokhoz helyi Ollama állítható be. A teljes útmutató az MCP-t, exportálást, frissítést és adatvédelmet is ismerteti. A webhely és a hosztolt szolgáltatás még nincs benne.

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)

---

## What it does

Amit alapból kap:

| Képesség | Amit kap |
|---|---|
| **A legtöbb kapcsolattal rendelkező komponensek** | A fogalmak, amelyeken minden keresztülfolyik — a gráf központi csomópontjai (más néven *god nodes*) |
| **Alrendszerek** | A gráf összefüggő csoportokra bontva (Leiden *communities*), mindegyik LLM-mentes címkével |
| **Fájlközi hivatkozások** | `calls` / `imports` / `inherits` / `mixes_in` feloldva ~40 nyelven át a tree-sitter AST segítségével |
| **Query, path, explain** | Tegyen fel egy kérdést, kövesse nyomon a két dolog közötti utat, vagy magyaráztasson el egy fogalmat, mindezt a `graph.json` ellenében |
| **Indoklás + dokumentumhivatkozások** | A `# NOTE:` / `# WHY:` megjegyzések és az ADR/RFC-hivatkozások elsőrangú csomópontokká válnak, amelyek a kódhoz kapcsolódnak |
| **A kódon túl** | A dokumentumok, PDF-ek, képek és videó/hang mind ugyanabba a gráfba képeződnek le |
| **Local-first** | A kódot lokálisan elemzi a tree-sitter (nincs LLM, semmi sem hagyja el a gépét); csak a dokumentumokon/médián végzett szemantikai futtatás hív meg egy backendet, és csak akkor, ha beállít egyet |

---

## Mikor forduljon a Syag-hoz

Forduljon a gráfhoz, amikor meg kell értenie egy kódbázist, nem csak végigolvasni:

| Helyzet | Mit kérdezzen a Syag-tól |
|---|---|
| Csatlakozás egy ismeretlen projekthez | „Magyarázd el, hogyan kapcsolódnak a fő komponensek." |
| Egy megosztott komponens módosítása | „Kövesd nyomon a hívóit és a függőségeit." |
| Egy hiba kivizsgálása | „Mutasd meg az utat e végpont és a tárolás között." |
| Korábbi munka újbóli áttekintése | „Keresd meg a releváns tervezési döntéseket és jegyzeteket." |

---

## Prerequisites

| Követelmény | Minimum | Ellenőrzés | Telepítés |
|---|---|---|---|
| Python | 3.11.5–3.14 | `python --version` | [python.org](https://www.python.org/downloads/) |
| uv *(ajánlott)* | bármely | `uv --version` | `curl -LsSf https://astral.sh/uv/install.sh \| sh` |
| pipx *(alternatíva)* | bármely | `pipx --version` | `pip install pipx` |

**macOS gyors telepítés (Homebrew):**
```bash
brew install python@3.12 uv
```

**Windows gyors telepítés:**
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

Majd futtassa egyszer a `syag install` parancsot. Felismeri, melyik asszisztenst használja, és regisztrálja a skillt, így nincs asszisztensenkénti beállítás. Nyissa meg az AI-asszisztensét, és írja be: `/syag .`

Ha az asszisztens-skillt a felhasználói profilja helyett az aktuális
repository-ba szeretné telepíteni, adja hozzá a `--project` kapcsolót:

```bash
syag install --project
syag install --project --platform codex
```

A projekt-hatókörű telepítések az aktuális könyvtárba írnak, például
`.claude/skills/syag/SKILL.md` vagy `.agents/skills/syag/SKILL.md` (plusz egy
`references/` kiegészítő, amelyet a skill igény szerint tölt be), és
`git add` tippet írnak ki a commitolható fájlokhoz.
A projekt-hatókörű telepítéseket támogató platformspecifikus parancsok ugyanazt a kapcsolót fogadják el,
például `syag claude install --project` vagy `syag codex install --project`.

> [!TIP]
> `command not found` hibába, egy Mac/Windows-on jelentkező `pip`-problémába, PowerShell-idézőjelezésbe, `uvx`-használatba, git-hook PATH-furcsaságokba vagy strict módba ütközik? Lásd: **[Installation](../USER_GUIDE.md)** és **[Troubleshooting](../USER_GUIDE.md)**.

<details>
<summary><b>Pick your platform</b> (20+ assistants, click to expand)</summary>

| Platform | Telepítési parancs |
|----------|----------------|
| Claude Code (Linux/Mac) | `syag install` |
| Claude Code (Windows) | `syag install` (automatikusan felismerve) vagy `syag install --platform windows` |
| CodeBuddy | `syag install --platform codebuddy` |
| Codex | `syag install --platform codex` (hívja meg a `$syag` paranccsal) |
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
| Agent Skills (keretrendszer-független) | `syag install --platform agents` (alias `--platform skills`) |
| Kiro IDE/CLI | `syag kiro install` |
| Pi coding agent | `syag install --platform pi`, plusz `syag pi guard install` a natív guardhoz |
| Cursor | `syag cursor install` |
| Devin CLI | `syag devin install` |
| Google Antigravity | `syag antigravity install` |

A Codex-felhasználóknak a párhuzamos kinyeréshez `multi_agent = true` is szükséges a `~/.codex/config.toml` fájl `[features]` szakaszában. A CodeBuddy ugyanazt az Agent eszközt és PreToolUse hook mechanizmust használja, mint a Claude Code. A Factory Droid a `Task` eszközt használja a párhuzamos szubügynök-küldéshez. Az OpenClaw és az Aider szekvenciális kinyerést használ (a párhuzamos ügynöktámogatás ezeken a platformokon még korai stádiumban van). A Trae az Agent eszközt használja a párhuzamos szubügynök-küldéshez, és **nem** támogatja a `PreToolUse` hookokat, ezért az AGENTS.md a mindig aktív mechanizmus.

A `--platform agents` (alias `--platform skills`) az általános, keretrendszer-független [Agent-Skills](https://github.com/anthropics/skills) helyeket célozza: a specifikáció felhasználó-globális `~/.agents/skills/` helyét (amelyet az `npx skills` és a specifikációnak megfelelő keretrendszerek olvasnak) a globális telepítéshez, és a `./.agents/skills/` helyet a projekt- (`--project`) telepítéshez. A puszta `syag install` szándékosan egyplatformos marad (Claude Code): használja a megnevezett `agents` platformot, ha azt szeretné, hogy a skillt bármely keretrendszer felfedezze, amely a `.agents/skills` helyet olvassa.

Pinek nincs `PreToolUse` hookja, ezért a `syag pi guard install` egy natív Pi-bővítményt regisztrál (a Pi saját `pi install <package directory>` parancsán keresztül), amely a telepített `syag hook-guard`-ot futtatja a Pi `read`, `grep`, `find` és keresés jellegű `bash` hívásai előtt. A friss/elavult gráfdöntések és a `SYAG_HOOK_STRICT=1` munkamenetenként egyszeri indexelt-olvasás elutasítása ugyanabból a házirendből származik, így a Pi megfelel a Claude Code hook-viselkedésének; az útmutatás egy `<system-reminder source="syag">` irányító üzenetként érkezik. Pi 0.58.4 vagy újabb szükséges hozzá: a korábbi verziók megengedték, hogy egy irányító üzenet kihagyja egy párhuzamos eszközhívás-köteg hátralévő részét. A csomag a Syag-telepítésen belül érkezik, ezért telepítse a Syag-t tartósan (`uv tool install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` vagy `pipx install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"`, nem `uvx`), indítsa újra a Pit telepítés vagy frissítés után, és távolítsa el a `syag pi guard uninstall` paranccsal. Csak a lokális fájlcélokat vizsgálja; a hooknak a `syag`-ra van szüksége egy abszolút, projekten kívüli `PATH`-bejegyzésben, két másodpercre és 256 KiB bemenetre/64 KiB kimenetre korlátozott hívás, és hiba esetén nyitva marad (fail open). Ugyanez a csomag betöltődik az [Oh My Pi](https://github.com/can1357/oh-my-pi) rendszerben is: `omp plugin install "$(syag pi guard path)"`. A regisztrált útvonal tartalmazza a Python verzióját és a venv-et, ezért futtassa újra a `syag pi guard install` parancsot bármelyik megváltoztatása után, és távolítsa el a régi bejegyzést a `pi remove <old path>` paranccsal.

> A Codex a `$syag` parancsot használja a `/syag` helyett.

</details>

<details>
<summary><b>Optional extras</b> (install only what you need)</summary>

| Extra | Mit ad hozzá | Telepítés |
|---|---|---|
| `pdf` | PDF-kinyerés | `uv tool install "syag[pdf] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `office` | `.docx` és `.xlsx` támogatás | `uv tool install "syag[office] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `google` | Google Sheets megjelenítés | `uv tool install "syag[google] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `video` | Videó-/hangátirat (faster-whisper + yt-dlp) | `uv tool install "syag[video] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `mcp` | MCP stdio-kiszolgáló | `uv tool install "syag[mcp] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `neo4j` | Neo4j push-támogatás | `uv tool install "syag[neo4j] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `falkordb` | FalkorDB push-támogatás | `uv tool install "syag[falkordb] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `svg` | SVG-gráfexport | `uv tool install "syag[svg] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `leiden` | Leiden közösségészlelés (graspologic Python < 3.13 esetén; natív backend 3.13+ esetén) | `uv tool install "syag[leiden] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `ollama` | Ollama helyi inferencia | `uv tool install "syag[ollama] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `openai` | OpenAI / OpenAI-kompatibilis API-k | `uv tool install "syag[openai] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `gemini` | Google Gemini API | `uv tool install "syag[gemini] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `anthropic` | Anthropic Claude API (`--backend claude`, az `ANTHROPIC_API_KEY`-t használja) | `uv tool install "syag[anthropic] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `bedrock` | AWS Bedrock (IAM-et használ, nincs API-kulcs) | `uv tool install "syag[bedrock] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `azure` | Azure OpenAI Service (`--backend azure`, az `AZURE_OPENAI_API_KEY` + `AZURE_OPENAI_ENDPOINT` értékeket használja) | `uv tool install "syag[openai] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `sql` | SQL-sémakinyerés | `uv tool install "syag[sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `postgres` | Élő PostgreSQL-introspekció (`--postgres DSN`) | `uv tool install "syag[postgres] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `dm` | BYOND DreamMaker `.dm`/`.dme` AST-kinyerés (szükség lehet C-fordítóra + `python3-dev`-re, ha egyetlen wheel sem illik a platformjához) | `uv tool install "syag[dm] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `terraform` | Terraform / HCL `.tf`/`.tfvars`/`.hcl` AST-kinyerés | `uv tool install "syag[terraform] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `pascal` | Pascal / Delphi `.pas`/`.dpr`/`.dpk`/`.inc` AST-kinyerés (pontosabb `calls`/`inherits` élek; hiányában egy regex-alapú kinyerőre vált) | `uv tool install "syag[pascal] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `ocaml` | OCaml `.ml`/`.mli` AST-kinyerés | `uv tool install "syag[ocaml] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `commonlisp` | Common Lisp `.lisp`/`.cl`/`.lsp`/`.asd` AST-kinyerés | `uv tool install "syag[commonlisp] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `robot` | Robot Framework `.robot`/`.resource` kinyerés (suite-ok, tesztesetek, kulcsszavak, kulcsszóhívási és resource-/library-import élek) | `uv tool install "syag[robot] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `chinese` | Kínai lekérdezés-szegmentálás (jieba) | `uv tool install "syag[chinese] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `all` | Mindent a fentiekből | `uv tool install "syag[all] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |

</details>

---

## Make your assistant always use the graph

Futtassa ezt egyszer a projektjében, miután felépített egy gráfot:

Futtassa egyszer a `syag <platform> install` parancsot a projektjében, például `syag claude install` vagy `syag codex install` (vagy `syag install --platform <name>`).

Ez egy kis konfigurációs fájlt ír ki, amely arra utasítja az asszisztensét, hogy a kódbázissal kapcsolatos kérdésekhez a tudásgráfot konzultálja, a szűkített lekérdezéseket, mint a `syag query "<question>"`, előnyben részesítve a teljes jelentés olvasásával vagy a nyers fájlok grep-elésével szemben.

- **Hook-platformok** (Claude Code, Gemini CLI): egy hook automatikusan elindul a keresés jellegű eszközhívások előtt (és Claude Code esetén, mielőtt a forrásfájlokat egyenként beolvasná a Read/Glob eszközökkel), és az asszisztensét a gráf felé tereli.
- **Utasításfájl-platformok** (Codex, OpenCode, Cursor stb.): a perzisztens utasításfájlok (`AGENTS.md`, `.cursor/rules/` stb.) ugyanazt a lekérdezés-első útmutatást nyújtják.

A `GRAPH_REPORT.md` továbbra is elérhető a széles körű architektúra-áttekintéshez.

Hogy pontosan mely fájlokat írja ki az egyes platformok (a CodeBuddy `CODEBUDDY.md` + `PreToolUse` hookjai, a Codex `AGENTS.md`-je, a Kilo natív `.kilo` beépülője, a Cursor `alwaysApply` szabálya és így tovább), azt a **[Always-on setup](../USER_GUIDE.md)** ismerteti.

A syag egyszerre minden platformról való eltávolításához: `syag uninstall` (adja hozzá a `--purge` kapcsolót a `syag-out/` törléséhez is). Vagy használja a platformspecifikus parancsot (pl. `syag claude uninstall`).

### CLI skills or MCP instructions?

A `syag install` által telepített utasítások és a Syag MCP-kapcsolattal biztosított utasítások a gráf lekérdezésének különböző módjait írják le:

| Beállítás | Használandó útmutatás | Lekérdezési hozzáférés |
|---|---|---|
| Helyi CLI és telepített asszisztens-skill | A `syag install` által kiírt platformutasítások | Futtassa a `syag query`, `syag path` és `syag explain` parancsokat a helyi gráf ellenében (alapértelmezés szerint `syag-out/`). |
| Csatlakoztatott Syag MCP-kiszolgáló | A kapcsolat utasításai és az adott kiszolgáló által felsorolt eszközök | Hívja meg a felsorolt MCP-eszközöket az adott kapcsolat által kiszolgált gráf ellenében. Az eszköznevek és -leírások a kiszolgálóból származnak. |

Mindkettő a szűkített gráflekérdezéseket ösztönzi a széles körű forráskeresések előtt. Válassza azokat az utasításokat, amelyek megfelelnek az asszisztense által ténylegesen elérhető eszközöknek; egyik blokk sem állapít meg univerzális elsőbbségi szabályt az asszisztense utasításfájljaira. Ha mindkét integrációt használja, állapítsa meg, melyik melyik gráfot kérdezi le, és válasszon egy elsődleges lekérdezési útvonalat ahelyett, hogy két feltétel nélküli utasításblokkot másolna az `AGENTS.md` fájlba.

A `syag install` a helyi asszisztens-integrációt telepíti; nem hoz létre MCP-kapcsolatot. Egy MCP-kliensnek nem kell helyi CLI-lekérdezéseket futtatnia ahhoz, hogy a csatlakoztatott kiszolgálóját használja. Egy helyben üzemeltetett kiszolgálónak továbbra is szüksége van saját Syag-telepítésre és gráfra, míg egy üzemeltetett kapcsolat olyan gráfot is kiszolgálhat, amely nincs jelen a kliens munkakönyvtárában. Ha a várt eszközök hiányoznak, ellenőrizze a megfelelő CLI-telepítést vagy MCP-kapcsolatot, ahelyett hogy a másik beállítás utasításait felcserélhetőnek tekintené.

---

## Csatlakoztassa ügynökét MCP-n keresztül

Install the local MCP extra from the official source. Configure the client with the absolute path to the installed `syag-mcp` executable and `--graph /absolute/project/syag-out/graph.json`. No hosted account is required. For OpenCode 2.x, see the [release notes](https://github.com/TheHalfMoon/Syag/releases/tag/v0.1.0) and the local guide.

| Eszköz | Mit csinál |
|---|---|
| `query_graph` | Tegyen fel egy kérdést természetes nyelven, és kapja vissza a releváns részgráfot |
| `shortest_path` | Kövesse nyomon, hogyan kapcsolódik két csomópont |
| `get_node` / `get_neighbors` | Keressen meg egy csomópontot és azt, amivel érintkezik |
| `get_community` / `god_nodes` | Az észlelt fürtök és a legtöbb kapcsolattal rendelkező csomópontok |
| `get_section` | Olvasson el egy címkézett régiót a gráfból |
| `graph_stats` | A gráf mérete, nyelvei és éleinek megoszlása |

A kiszolgáló pull request-eszközöket is elérhetővé tesz (`list_prs`, `get_pr_impact`, `triage_prs`), így az ügynöke a gráf kontextusával tudja áttekinteni a pull requesteket.

---

## What's in the report

A `GRAPH_REPORT.md` összefoglalja a legtöbb kapcsolattal rendelkező komponenseket, az alrendszereket és a kulcsfontosságú utakat a széles körű architektúra-áttekintéshez. Hogyan épül fel a gráf, és mit tartalmaz: **[How syag works](../USER_GUIDE.md)**.

---

## What files it handles: ~40 languages

A syag ~40 programozási nyelvet elemez lokálisan a tree-sitter AST segítségével, és a dokumentumokat, PDF-eket, képeket és hang-/videóanyagokat egy opcionális szemantikai futtatáson át képezi le. Teljes lista: **[Supported inputs](../USER_GUIDE.md)**.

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

Lásd lentebb a [teljes parancsreferenciát](#full-command-reference).

---

## Ignoring files

A syag tiszteletben tartja a `.gitignore` fájlt, és támogatja a `--exclude` mintákat, valamint egy projekt `.syagignore` fájlt. Részletek: **[Configuration](../USER_GUIDE.md)**.

## Project configuration

Hozzon létre egy `.syagrc` fájlt a szkennelési gyökérben azokhoz a beállításokhoz, amelyek a projekthez tartoznak, nem pedig egyetlen futtatáshoz. Soronként egy `key=value`; a `#` karakterrel kezdődő sorok megjegyzések.

**Nem egyértelmű kiterjesztések.** Egyes kiterjesztések különböző projektekben különböző nyelveket jelentenek: a `.inc` a pfSense-en PHP, egy Delphi-fában Pascal, máshol SQL vagy assembly; a `.h` C vagy C++; a `.m` Objective-C vagy MATLAB. A syag-nak egyetlen globális alapértelmezést kell választania, és amikor rosszul választ, a fájl nem bukik el: rossz nyelvként elemzi, és egy maréknyi véletlenszerű csomópontot eredményez, így a gráf népesnek tűnik, miközben a valódi szimbólumok hiányoznak. Deklarálja, hogy a kiterjesztés mit jelent a repójában:

```
# .syagrc
# A language name:
language.inc=php
# Or an extension syag already knows:
language.tpl=.ts
# Baked into the git hooks (see Team setup):
viz_node_limit=0
```

A deklaráció végigfut az osztályozáson, a kinyerő kiválasztásán, a nyelvtanon és feloldáson, az importokon, a `syag watch`-on és az AST-gyorsítótáron (egy más nyelven újraelemzett fájl soha nem használja fel újra a régi bejegyzést), és ugyanazt a `.syagrc` fájlt olvassa az `extract`, az `update`, a hookok, az MCP-kiszolgáló és a `/syag` skill. Az elgépelést egyszer jelenti a stderr-en, és a szkennelés az alapértelmezésekkel folytatódik. Hogyan hatnak egymásra a deklarációk a gyorsítótárazással, az inkrementális újraépítésekkel és az import-feloldással: **[Configuration](../USER_GUIDE.md)**.

---

## Team setup

Commitolja vagy ossza meg a gráfot, hogy az egész csapata ugyanazt a kontextust kérdezze le, és ellenőrizze a pull requesteket gráfkontextussal. Lásd: **[Share context with your team](../USER_GUIDE.md)** és **[Review pull requests](../USER_GUIDE.md)**.

---

## Using the graph directly

Az AI-asszisztensén túl a `graph.json` fájlt közvetlenül a CLI-ből is lekérdezheti a `syag query`, `syag path` és `syag explain` parancsokkal. A több csomópontra illeszkedő nevet elutasítja, és a jelölteket felsorolja ahelyett, hogy találgatna. A szkriptek a kilépési kódból olvashatják ki az eredményt: `0` egy válasz, `3` egy nem egyértelmű név, `4` nincs illeszkedő csomópont. Lásd: **[Ask better graph questions](../USER_GUIDE.md)** és a **[query reference](../USER_GUIDE.md)**.

---

## Environment variables

A backendeket, API-kulcsokat, hook-viselkedést és finomhangolást környezeti változók vezérlik. Teljes táblázat: **[Configuration](../USER_GUIDE.md)**.

---

## Privacy

- **Kódfájlok**: lokálisan feldolgozva a tree-sitter segítségével. Semmi sem hagyja el a gépét. Egy csak kódot tartalmazó korpuszhoz nincs szükség API-kulcsra: a `syag extract` teljesen offline fut. Vegyes repo esetén adja hozzá a `--code-only` kapcsolót, hogy csak a kódot indexelje, és kihagyja a dokumentumokat/PDF-eket/képeket, amelyekhez egyébként LLM kellene.
- **Videó / hang**: lokálisan átírva a faster-whisper segítségével. Semmi sem hagyja el a gépét.
- **Dokumentumok, PDF-ek, képek**: szemantikai kinyerésre elküldve az AI-asszisztensének (a `/syag` skillen keresztül, azzal a modellel, amelyet az IDE-munkamenete futtat). A fej nélküli `syag extract` a következők egyikét igényli: `GEMINI_API_KEY` / `GOOGLE_API_KEY` (Gemini), `MOONSHOT_API_KEY` (Kimi), `ANTHROPIC_API_KEY` (Claude), `OPENAI_API_KEY` (OpenAI), `DEEPSEEK_API_KEY` (DeepSeek), egy futó Ollama-példány (`OLLAMA_BASE_URL`), AWS-hitelesítő adatok a standard provider-láncon keresztül (Bedrock - nincs szükség API-kulcsra, IAM-et használ), vagy a `claude` CLI-bináris (Claude Code - nincs szükség API-kulcsra, az Ön Claude-előfizetését használja). A `--dedup-llm` kapcsoló ugyanazt a kulcsot használja.
- **Adatrezidencia**: a `syag extract` automatikusan felismeri, melyik providert használja, annak alapján, hogy melyik API-kulcs van beállítva (prioritás: Gemini → Kimi → Claude → OpenAI → DeepSeek → Azure → Bedrock → Ollama). Adatrezidencia-követelményekkel rendelkező kód esetén használja a `--backend ollama` (teljesen lokális) beállítást, vagy adjon meg egy explicit `--backend` kapcsolót. A Kimi (`MOONSHOT_API_KEY`) a kínai Moonshot AI-kiszolgálókra irányít.
- **Nincs telemetria**, nincs használatkövetés, nincs analitika.
- **Lekérdezés-naplózás**: minden `syag query`, `syag path`, `syag explain` és MCP `query_graph` hívás a `~/.cache/syag-queries.log` fájlba naplózódik JSON Lines formátumban (időbélyeg, kérdés, korpusz, visszaadott csomópontok, időtartam). A teljes részgráf-válaszok alapértelmezés szerint **nem** tárolódnak. Állítsa be a `SYAG_QUERY_LOG_DISABLE=1` értéket a kikapcsoláshoz, vagy a `SYAG_QUERY_LOG=/dev/null` értéket a kódút letiltása nélküli elnémításhoz.

---

## Troubleshooting

Gyakori telepítési és kinyerési problémák és azok megoldásai: **[Troubleshooting](../USER_GUIDE.md)**.

---

## Full command reference

Minden parancs és flag, példákkal: **[CLI reference](../USER_GUIDE.md)**.

---

## Reference additions

See [the full technical reference](../REFERENCE.md) for additional labeling limits, query configuration, the latest CLI options and examples. Hosted features are outside the local release. The original translated technical material is adapted from the licensed donor; native-language review is pending. The bare install command defaults to Claude Code; select your platform explicitly. Set SYAG_BACKEND=none for deterministic code-only use, because a backend can be auto-detected. Prefer the local guide for the current tested workflow.
