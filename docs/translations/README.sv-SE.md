# Syag — Snabbstart

Syag omvandlar lokal källkod och dokument till en sökbar kunskapsgraf för utvecklare och kodassistenter.

## Installation

Installera Git och uv. Paketet är ännu inte publicerat på PyPI; använd den officiella källan.

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"
syag --help
~~~

## Lokal analys

Ställ in backend på none i projektmappen. Kodanalysen kräver då varken modell eller betalt API.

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

## Sökning och integration

Ersätt funktionsnamnen med namn från ditt projekt och välj endast den integration du behöver. Kontrollera resultaten.

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## Mer information

För dokument kan lokal Ollama konfigureras. Den fullständiga guiden täcker MCP, export, uppdateringar och integritet. Webbplats och värdtjänst ingår ännu inte.

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)

---

## Vad den gör

Vad du får direkt ur lådan:

| Funktion | Vad du får |
|---|---|
| **Mest sammankopplade komponenter** | Begreppen som allt flödar genom — grafens hubbar (även kallade *god nodes*) |
| **Delsystem** | Grafen uppdelad i sammanhängande grupper (Leiden *gemenskaper*), var och en med en LLM-fri etikett |
| **Länkar mellan filer** | `calls` / `imports` / `inherits` / `mixes_in` upplösta över ~40 språk via tree-sitter AST |
| **Query, path, explain** | Ställ en fråga, spåra vägen mellan två saker, eller förklara ett begrepp, allt mot `graph.json` |
| **Motivering + dokumentreferenser** | `# NOTE:` / `# WHY:`-kommentarer och ADR/RFC-citeringar blir förstklassiga noder länkade till koden |
| **Bortom kod** | Dokument, PDF-filer, bilder och video/ljud kartläggs alla in i samma graf |
| **Lokalt först** | Kod parsas lokalt med tree-sitter (ingen LLM, inget lämnar din maskin); endast den semantiska genomgången av dokument/media anropar en backend, och endast om du konfigurerar en |

---

## När du ska ta till Syag

Ta till grafen när du behöver förstå en kodbas, inte bara läsa igenom den:

| Situation | Vad du frågar Syag |
|---|---|
| Att komma in i ett obekant projekt | "Förklara hur huvudkomponenterna hänger ihop." |
| Att ändra en delad komponent | "Spåra dess anropare och beroenden." |
| Att undersöka en bugg | "Visa vägen mellan den här slutpunkten och lagringen." |
| Att återvända till tidigare arbete | "Hitta de relevanta designbesluten och anteckningarna." |

---

## Förutsättningar

| Krav | Minimum | Kontrollera | Installera |
|---|---|---|---|
| Python | 3.11.5–3.14 | `python --version` | [python.org](https://www.python.org/downloads/) |
| uv *(rekommenderas)* | valfri | `uv --version` | `curl -LsSf https://astral.sh/uv/install.sh \| sh` |
| pipx *(alternativ)* | valfri | `pipx --version` | `pip install pipx` |

**Snabbinstallation på macOS (Homebrew):**
```bash
brew install python@3.12 uv
```

**Snabbinstallation på Windows:**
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

Kör sedan `syag install` en gång. Den upptäcker vilken assistent du kör och registrerar färdigheten, så det finns ingen uppsättning per assistent. Öppna din AI-assistent och skriv `/syag .`

För att installera assistentfärdigheten i det aktuella förrådet i stället för din
användarprofil, lägg till `--project`:

```bash
syag install --project
syag install --project --platform codex
```

Projektavgränsade installationer skrivs under den aktuella katalogen, till exempel
`.claude/skills/syag/SKILL.md` eller `.agents/skills/syag/SKILL.md` (plus en
`references/`-sidofil som färdigheten laddar vid behov), och
skriver ut en `git add`-ledtråd för filer som kan checkas in.
Kommandon per plattform som stöder projektavgränsade installationer accepterar samma flagga,
till exempel `syag claude install --project` eller `syag codex install --project`.

> [!TIP]
> Stöter du på `command not found`, ett `pip`-problem på Mac/Windows, PowerShell-citering, `uvx`-användning, PATH-egenheter med git-hooks eller strikt läge? Se **[Installation](../USER_GUIDE.md)** och **[Felsökning](../USER_GUIDE.md)**.

<details>
<summary><b>Välj din plattform</b> (20+ assistenter, klicka för att expandera)</summary>

| Plattform | Installationskommando |
|----------|----------------|
| Claude Code (Linux/Mac) | `syag install` |
| Claude Code (Windows) | `syag install` (upptäcks automatiskt) eller `syag install --platform windows` |
| CodeBuddy | `syag install --platform codebuddy` |
| Codex | `syag install --platform codex` (anropa med `$syag`) |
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
| Agent Skills (korsramverk) | `syag install --platform agents` (alias `--platform skills`) |
| Kiro IDE/CLI | `syag kiro install` |
| Pi coding agent | `syag install --platform pi`, plus `syag pi guard install` för den inbyggda vakten |
| Cursor | `syag cursor install` |
| Devin CLI | `syag devin install` |
| Google Antigravity | `syag antigravity install` |

Codex-användare behöver även `multi_agent = true` under `[features]` i `~/.codex/config.toml` för parallell extraktion. CodeBuddy använder samma Agent-verktyg och PreToolUse-hookmekanism som Claude Code. Factory Droid använder `Task`-verktyget för parallell utskickning av subagenter. OpenClaw och Aider använder sekventiell extraktion (stöd för parallella agenter är fortfarande tidigt på dessa plattformar). Trae använder Agent-verktyget för parallell utskickning av subagenter och stöder **inte** `PreToolUse`-hooks, så AGENTS.md är den alltid aktiva mekanismen.

`--platform agents` (alias `--platform skills`) riktar in sig på de generiska korsramverksplatserna för [Agent-Skills](https://github.com/anthropics/skills): specifikationens användarglobala `~/.agents/skills/` (läses av `npx skills` och specifikationsenliga ramverk) för en global installation, och `./.agents/skills/` för en projektinstallation (`--project`). Det blotta `syag install` förblir enplattform (Claude Code) avsiktligt: använd den namngivna `agents`-plattformen när du vill att färdigheten ska kunna upptäckas av vilket ramverk som helst som läser `.agents/skills`.

Pi har ingen `PreToolUse`-hook, så `syag pi guard install` registrerar en inbyggd Pi-utökning (via Pis eget `pi install <package directory>`) som kör den installerade `syag hook-guard` före Pis `read`-, `grep`-, `find`- och sökliknande `bash`-anrop. Beslut om färsk/inaktuell graf och `SYAG_HOOK_STRICT=1`-nekandet av indexerad läsning en gång per session kommer från samma policy, så Pi matchar Claude Codes hook-beteende; vägledningen anländer som ett `<system-reminder source="syag">`-styrmeddelande. Det kräver Pi 0.58.4 eller nyare: tidigare versioner lät ett styrmeddelande hoppa över resten av en parallell verktygsanropssats. Paketet levereras inuti Syag-installationen, så installera Syag beständigt (`uv tool install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` eller `pipx install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"`, inte `uvx`), starta om Pi efter installation eller uppgradering, och ta bort det med `syag pi guard uninstall`. Endast lokala filmål inspekteras; hooken behöver `syag` på en absolut `PATH`-post utanför projektet, är begränsad till ett anrop på två sekunder med 256 KiB in/64 KiB ut, och fallerar öppet. Samma paket laddas även i [Oh My Pi](https://github.com/can1357/oh-my-pi): `omp plugin install "$(syag pi guard path)"`. Den registrerade sökvägen innehåller Python-versionen och venv, så kör `syag pi guard install` igen efter att du ändrat någondera, och ta bort den gamla posten med `pi remove <old path>`.

> Codex använder `$syag` i stället för `/syag`.

</details>

<details>
<summary><b>Valfria tillägg</b> (installera bara det du behöver)</summary>

| Tillägg | Vad det lägger till | Installera |
|---|---|---|
| `pdf` | PDF-extraktion | `uv tool install "syag[pdf] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `office` | Stöd för `.docx` och `.xlsx` | `uv tool install "syag[office] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `google` | Rendering av Google Sheets | `uv tool install "syag[google] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `video` | Transkribering av video/ljud (faster-whisper + yt-dlp) | `uv tool install "syag[video] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `mcp` | MCP stdio-server | `uv tool install "syag[mcp] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `neo4j` | Stöd för push till Neo4j | `uv tool install "syag[neo4j] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `falkordb` | Stöd för push till FalkorDB | `uv tool install "syag[falkordb] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `svg` | SVG-grafexport | `uv tool install "syag[svg] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `leiden` | Leiden-gemenskapsdetektering (graspologic på Python < 3.13; inbyggd backend på 3.13+) | `uv tool install "syag[leiden] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `ollama` | Lokal inferens med Ollama | `uv tool install "syag[ollama] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `openai` | OpenAI / OpenAI-kompatibla API:er | `uv tool install "syag[openai] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `gemini` | Google Gemini API | `uv tool install "syag[gemini] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `anthropic` | Anthropic Claude API (`--backend claude`, använder `ANTHROPIC_API_KEY`) | `uv tool install "syag[anthropic] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `bedrock` | AWS Bedrock (använder IAM, ingen API-nyckel) | `uv tool install "syag[bedrock] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `azure` | Azure OpenAI Service (`--backend azure`, använder `AZURE_OPENAI_API_KEY` + `AZURE_OPENAI_ENDPOINT`) | `uv tool install "syag[openai] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `sql` | Extraktion av SQL-schema | `uv tool install "syag[sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `postgres` | Live-introspektion av PostgreSQL (`--postgres DSN`) | `uv tool install "syag[postgres] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `dm` | BYOND DreamMaker `.dm`/`.dme` AST-extraktion (kan behöva en C-kompilator + `python3-dev` om inget wheel matchar din plattform) | `uv tool install "syag[dm] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `terraform` | Terraform / HCL `.tf`/`.tfvars`/`.hcl` AST-extraktion | `uv tool install "syag[terraform] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `pascal` | Pascal / Delphi `.pas`/`.dpr`/`.dpk`/`.inc` AST-extraktion (mer exakta `calls`/`inherits`-kanter; faller tillbaka på en regex-extraktor när den saknas) | `uv tool install "syag[pascal] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `ocaml` | OCaml `.ml`/`.mli` AST-extraktion | `uv tool install "syag[ocaml] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `commonlisp` | Common Lisp `.lisp`/`.cl`/`.lsp`/`.asd` AST-extraktion | `uv tool install "syag[commonlisp] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `robot` | Robot Framework `.robot`/`.resource`-extraktion (sviter, testfall, nyckelord, kanter för nyckelordsanrop och resurs-/biblioteksimport) | `uv tool install "syag[robot] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `chinese` | Kinesisk frågesegmentering (jieba) | `uv tool install "syag[chinese] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `all` | Allt ovanstående | `uv tool install "syag[all] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |

</details>

---

## Få din assistent att alltid använda grafen

Kör detta en gång i ditt projekt efter att du har byggt en graf:

Kör `syag <platform> install` en gång i ditt projekt, till exempel `syag claude install` eller `syag codex install` (eller `syag install --platform <name>`).

Detta skriver en liten konfigurationsfil som säger åt din assistent att konsultera kunskapsgrafen för frågor om kodbasen, och föredra avgränsade frågor som `syag query "<question>"` framför att läsa hela rapporten eller greppa råa filer.

- **Hook-plattformar** (Claude Code, Gemini CLI): en hook utlöses automatiskt före sökliknande verktygsanrop (och, på Claude Code, innan källfiler läses en och en via Read/Glob-verktygen) och styr din assistent mot grafvägen.
- **Instruktionsfilsplattformar** (Codex, OpenCode, Cursor, m.fl.): beständiga instruktionsfiler (`AGENTS.md`, `.cursor/rules/`, m.m.) ger samma frågan-först-vägledning.

`GRAPH_REPORT.md` är fortfarande tillgänglig för bred arkitekturgranskning.

Exakt vilka filer varje plattform skriver (CodeBuddys `CODEBUDDY.md` + `PreToolUse`-hooks, Codex `AGENTS.md`, Kilos inbyggda `.kilo`-plugin, Cursors `alwaysApply`-regel och så vidare) beskrivs i **[Alltid aktiv-uppsättning](../USER_GUIDE.md)**.

För att ta bort syag från alla plattformar på en gång: `syag uninstall` (lägg till `--purge` för att även radera `syag-out/`). Eller använd kommandot per plattform (t.ex. `syag claude uninstall`).

### CLI-färdigheter eller MCP-instruktioner?

Instruktionerna som installeras av `syag install` och de som medföljer en Syag MCP-anslutning beskriver olika sätt att fråga en graf:

| Uppsättning | Vägledning att använda | Frågeåtkomst |
|---|---|---|
| Lokal CLI och installerad assistentfärdighet | Plattformsinstruktionerna som skrivs av `syag install` | Kör `syag query`, `syag path` och `syag explain` mot den lokala grafen (`syag-out/` som standard). |
| Ansluten Syag MCP-server | Anslutningens instruktioner och verktygen som den servern listar | Anropa de listade MCP-verktygen mot grafen som den anslutningen betjänar. Verktygsnamn och beskrivningar kommer från servern. |

Båda uppmuntrar avgränsade graffrågor före breda källsökningar. Välj de instruktioner som matchar de verktyg din assistent faktiskt har åtkomst till; ingetdera blocket etablerar en universell företrädesregel för din assistents instruktionsfiler. Om du använder båda integrationerna, identifiera vilken graf var och en frågar och välj en primär frågeväg i stället för att kopiera två ovillkorliga instruktionsblock till `AGENTS.md`.

`syag install` installerar den lokala assistentintegrationen; den etablerar ingen MCP-anslutning. En MCP-klient behöver inte köra lokala CLI-frågor för att använda sin anslutna server. En lokalt hostad server behöver fortfarande sin egen Syag-installation och graf, medan en hostad anslutning kan betjäna en graf som inte finns i klientens arbetskatalog. Om de förväntade verktygen saknas, kontrollera den relevanta CLI-installationen eller MCP-anslutningen i stället för att behandla den andra uppsättningens instruktioner som utbytbara.

---

## Anslut din agent via MCP

Install the local MCP extra from the official source. Configure the client with the absolute path to the installed `syag-mcp` executable and `--graph /absolute/project/syag-out/graph.json`. No hosted account is required. For OpenCode 2.x, see the [release notes](https://github.com/TheHalfMoon/Syag/releases/tag/v0.1.0) and the local guide.

| Verktyg | Vad det gör |
|---|---|
| `query_graph` | Ställ en fråga i klarspråk och få tillbaka den relevanta delgrafen |
| `shortest_path` | Spåra hur två noder hänger ihop |
| `get_node` / `get_neighbors` | Slå upp en nod och vad den rör vid |
| `get_community` / `god_nodes` | Detekterade kluster och de mest sammankopplade hubbarna |
| `get_section` | Läs en märkt region av grafen |
| `graph_stats` | Grafens storlek, språk och kantfördelning |

Servern exponerar även PR-verktyg (`list_prs`, `get_pr_impact`, `triage_prs`) så att din agent kan granska pull requests med grafkontext.

---

## Vad som finns i rapporten

`GRAPH_REPORT.md` sammanfattar de mest sammankopplade komponenterna, delsystemen och viktiga vägar för bred arkitekturgranskning. Hur grafen byggs och vad den innehåller: **[Så fungerar syag](../USER_GUIDE.md)**.

---

## Vilka filer den hanterar: ~40 languages

syag parsar ~40 programmeringsspråk lokalt med tree-sitter AST, och kartlägger dokument, PDF-filer, bilder och ljud/video genom en valfri semantisk genomgång. Fullständig lista: **[Inmatningar som stöds](../USER_GUIDE.md)**.

---

## Vanliga kommandon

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

Se den [fullständiga kommandoreferensen](#full-command-reference) nedan.

---

## Ignorera filer

syag respekterar `.gitignore` och stöder `--exclude`-mönster och en projekt-`.syagignore`. Detaljer: **[Konfiguration](../USER_GUIDE.md)**.

## Projektkonfiguration

Skapa en `.syagrc` i skanningsroten för inställningar som hör till projektet snarare än till en enskild körning. Ett `key=value` per rad; rader som börjar med `#` är kommentarer.

**Tvetydiga filändelser.** Vissa filändelser betyder olika språk i olika projekt: `.inc` är PHP på pfSense, Pascal i ett Delphi-träd, SQL eller assembler på andra ställen; `.h` är C eller C++; `.m` är Objective-C eller MATLAB. syag måste välja ett globalt standardvärde, och när det väljer fel misslyckas filen inte: den parsas som fel språk och ger en handfull tillfälliga noder, så grafen ser befolkad ut medan de verkliga symbolerna saknas. Deklarera vad filändelsen betyder i ditt förråd:

```
# .syagrc
# A language name:
language.inc=php
# Or an extension syag already knows:
language.tpl=.ts
# Baked into the git hooks (see Team setup):
viz_node_limit=0
```

Deklarationen flödar genom klassificering, val av extraktor, grammatik och resolution, importer, `syag watch` och AST-cachen (en fil som parsas om under ett annat språk återanvänder aldrig den gamla posten), och samma `.syagrc` läses av `extract`, `update`, hookarna, MCP-servern och `/syag`-färdigheten. Ett skrivfel rapporteras en gång på stderr och skanningen fortsätter med standardvärdena. Hur deklarationer samspelar med cachning, inkrementella ombyggen och importresolution: **[Konfiguration](../USER_GUIDE.md)**.

---

## Teaminställning

Checka in eller dela grafen så att hela ditt team frågar mot samma kontext, och granska pull requests med grafkontext. Se **[Dela kontext med ditt team](../USER_GUIDE.md)** och **[Granska pull requests](../USER_GUIDE.md)**.

---

## Använda grafen direkt

Utöver din AI-assistent kan du fråga `graph.json` direkt från CLI med `syag query`, `syag path` och `syag explain`. Ett namn som matchar flera noder avvisas med kandidaterna listade i stället för att gissas. Skript kan läsa utfallet från slutkoden: `0` ett svar, `3` ett tvetydigt namn, `4` ingen matchande nod. Se **[Ställ bättre graffrågor](../USER_GUIDE.md)** och **[frågereferensen](../USER_GUIDE.md)**.

---

## Miljövariabler

Backends, API-nycklar, hook-beteende och finjustering styrs av miljövariabler. Fullständig tabell: **[Konfiguration](../USER_GUIDE.md)**.

---

## Integritet

- **Kodfiler**: bearbetas lokalt via tree-sitter. Inget lämnar din maskin. Ett korpus med enbart kod kräver ingen API-nyckel: `syag extract` körs helt offline. I ett blandat förråd, lägg till `--code-only` för att indexera endast koden och hoppa över dokument/PDF-filer/bilder som annars skulle behöva en LLM.
- **Video / ljud**: transkriberas lokalt med faster-whisper. Inget lämnar din maskin.
- **Dokument, PDF-filer, bilder**: skickas till din AI-assistent för semantisk extraktion (via `/syag`-färdigheten, med den modell din IDE-session kör). Huvudlös `syag extract` kräver `GEMINI_API_KEY` / `GOOGLE_API_KEY` (Gemini), `MOONSHOT_API_KEY` (Kimi), `ANTHROPIC_API_KEY` (Claude), `OPENAI_API_KEY` (OpenAI), `DEEPSEEK_API_KEY` (DeepSeek), en körande Ollama-instans (`OLLAMA_BASE_URL`), AWS-autentiseringsuppgifter via den standardmässiga leverantörskedjan (Bedrock - ingen API-nyckel behövs, använder IAM), eller `claude`-CLI-binären (Claude Code - ingen API-nyckel behövs, använder din Claude-prenumeration). Flaggan `--dedup-llm` använder samma nyckel.
- **Datahemvist**: `syag extract` upptäcker automatiskt vilken leverantör som ska användas baserat på vilken API-nyckel som är satt (prioritet: Gemini → Kimi → Claude → OpenAI → DeepSeek → Azure → Bedrock → Ollama). För kod med krav på datahemvist, använd `--backend ollama` (helt lokal) eller ange en uttrycklig `--backend`-flagga. Kimi (`MOONSHOT_API_KEY`) dirigeras till Moonshot AI-servrar i Kina.
- **Ingen telemetri**, ingen användningsspårning, ingen analys.
- **Frågeloggning**: varje anrop av `syag query`, `syag path`, `syag explain` och MCP `query_graph` loggas till `~/.cache/syag-queries.log` i JSON Lines-format (tidsstämpel, fråga, korpus, returnerade noder, varaktighet). Fullständiga delgrafssvar lagras **inte** som standard. Sätt `SYAG_QUERY_LOG_DISABLE=1` för att välja bort, eller `SYAG_QUERY_LOG=/dev/null` för att tysta utan att inaktivera kodvägen.

---

## Felsökning

Vanliga installations- och extraktionsproblem och deras lösningar: **[Felsökning](../USER_GUIDE.md)**.

---

## Fullständig kommandoreferens

Alla kommandon och flaggor, med exempel: **[CLI-referens](../USER_GUIDE.md)**.

---

## Reference additions

See [the full technical reference](../REFERENCE.md) for additional labeling limits, query configuration, the latest CLI options and examples. Hosted features are outside the local release. The original translated technical material is adapted from the licensed donor; native-language review is pending. The bare install command defaults to Claude Code; select your platform explicitly. Set SYAG_BACKEND=none for deterministic code-only use, because a backend can be auto-detected. Prefer the local guide for the current tested workflow.
