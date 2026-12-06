# Syag — Snel aan de slag

Syag zet lokale broncode en documenten om in een doorzoekbare kennisgraaf voor ontwikkelaars en programmeerassistenten.

## Installatie

Installeer Git en uv. Het pakket is nog niet op PyPI gepubliceerd; gebruik de officiële bron.

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"
syag --help
~~~

## Lokale analyse

Stel in de projectmap de backend in op none. Codeanalyse vereist dan geen model of betaalde API.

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

## Zoeken en integratie

Vervang functienamen door die uit je project en kies alleen de benodigde integratie. Controleer de resultaten.

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## Meer informatie

Voor documenten kun je lokale Ollama configureren. De volledige handleiding behandelt MCP, exports, updates en privacy. Website en gehoste dienst zijn nog niet inbegrepen.

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)

---

## Wat het doet

Wat je meteen uit de doos krijgt:

| Capability | What you get |
|---|---|
| **Meest verbonden componenten** | De concepten waar alles doorheen stroomt — de hubs van de graaf (ook wel *god nodes*) |
| **Subsystemen** | De graaf opgedeeld in samenhangende groepen (Leiden *communities*), elk met een LLM-vrij label |
| **Cross-file-verbanden** | `calls` / `imports` / `inherits` / `mixes_in` opgelost over ~40 talen via tree-sitter AST |
| **Query, path, explain** | Stel een vraag, traceer het pad tussen twee dingen, of laat één concept uitleggen, allemaal tegen `graph.json` |
| **Onderbouwing + docverwijzingen** | `# NOTE:` / `# WHY:`-opmerkingen en ADR/RFC-citaten worden eersterangs nodes die aan de code zijn gekoppeld |
| **Verder dan code** | Documentatie, PDF's, afbeeldingen en video/audio komen allemaal in dezelfde graaf terecht |
| **Local-first** | Code wordt lokaal geparset met tree-sitter (geen LLM, niets verlaat je machine); alleen de semantische verwerkingsslag over documentatie/media roept een backend aan, en alleen als je er een configureert |

---

## Wanneer je naar Syag grijpt

Grijp naar de graaf wanneer je een codebase moet begrijpen, niet alleen doorlezen:

| Situatie | Wat je aan Syag vraagt |
|---|---|
| Een onbekend project binnenkomen | "Leg uit hoe de belangrijkste componenten met elkaar verbonden zijn." |
| Een gedeelde component wijzigen | "Traceer de aanroepers en afhankelijkheden ervan." |
| Een bug onderzoeken | "Toon het pad tussen dit eindpunt en de opslag." |
| Eerder werk opnieuw bekijken | "Vind de relevante ontwerpbeslissingen en notities." |

---

## Vereisten

| Requirement | Minimum | Check | Install |
|---|---|---|---|
| Python | 3.11.5–3.14 | `python --version` | [python.org](https://www.python.org/downloads/) |
| uv *(aanbevolen)* | any | `uv --version` | `curl -LsSf https://astral.sh/uv/install.sh \| sh` |
| pipx *(alternatief)* | any | `pipx --version` | `pip install pipx` |

**Snelle installatie op macOS (Homebrew):**
```bash
brew install python@3.12 uv
```

**Snelle installatie op Windows:**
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

Draai daarna `syag install` één keer. Het detecteert welke assistent je draait en registreert de skill, zodat er geen configuratie per assistent nodig is. Open je AI-assistent en typ `/syag .`

Om de assistent-skill in de huidige repository te installeren in plaats van in je
gebruikersprofiel, voeg `--project` toe:

```bash
syag install --project
syag install --project --platform codex
```

Project-gebonden installaties schrijven onder de huidige map, bijvoorbeeld
`.claude/skills/syag/SKILL.md` of `.agents/skills/syag/SKILL.md` (plus een
`references/`-bijbestand dat de skill op aanvraag laadt), en
tonen een `git add`-hint voor bestanden die gecommit kunnen worden.
Per-platform commando's die project-gebonden installaties ondersteunen accepteren dezelfde flag,
bijvoorbeeld `syag claude install --project` of `syag codex install --project`.

> [!TIP]
> Loop je tegen `command not found` aan, een `pip`-probleem op Mac/Windows, PowerShell-quoting, `uvx`-gebruik, git-hook-PATH-eigenaardigheden of strict mode? Zie **[Installation](../USER_GUIDE.md)** en **[Troubleshooting](../USER_GUIDE.md)**.

<details>
<summary><b>Pick your platform</b> (20+ assistants, click to expand)</summary>

| Platform | Install command |
|----------|----------------|
| Claude Code (Linux/Mac) | `syag install` |
| Claude Code (Windows) | `syag install` (auto-detected) or `syag install --platform windows` |
| CodeBuddy | `syag install --platform codebuddy` |
| Codex | `syag install --platform codex` (aanroepen met `$syag`) |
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
| Pi coding agent | `syag install --platform pi`, plus `syag pi guard install` voor de native guard |
| Cursor | `syag cursor install` |
| Devin CLI | `syag devin install` |
| Google Antigravity | `syag antigravity install` |

Codex-gebruikers hebben ook `multi_agent = true` nodig onder `[features]` in `~/.codex/config.toml` voor parallelle extractie. CodeBuddy gebruikt hetzelfde Agent-tool- en PreToolUse-hookmechanisme als Claude Code. Factory Droid gebruikt het `Task`-tool voor parallelle subagent-dispatch. OpenClaw en Aider gebruiken sequentiële extractie (parallelle agent-ondersteuning staat op die platforms nog in de kinderschoenen). Trae gebruikt het Agent-tool voor parallelle subagent-dispatch en ondersteunt **geen** `PreToolUse`-hooks, dus AGENTS.md is daar het altijd-aan mechanisme.

`--platform agents` (alias `--platform skills`) richt zich op de generieke cross-framework [Agent-Skills](https://github.com/anthropics/skills)-locaties: de door de spec gedefinieerde gebruikersbrede `~/.agents/skills/` (gelezen door `npx skills` en spec-conforme frameworks) voor een globale installatie, en `./.agents/skills/` voor een project-installatie (`--project`). Het kale `syag install` blijft bewust single-platform (Claude Code): gebruik het benoemde `agents`-platform wanneer je wilt dat de skill vindbaar is voor elk framework dat `.agents/skills` leest.

Pi heeft geen `PreToolUse`-hook, dus `syag pi guard install` registreert een native Pi-extensie (via Pi's eigen `pi install <package directory>`) die de geïnstalleerde `syag hook-guard` uitvoert vóór Pi's `read`-, `grep`-, `find`- en zoek-achtige `bash`-aanroepen. Beslissingen over een verse/verouderde graaf en de `SYAG_HOOK_STRICT=1` eenmalige-per-sessie weigering van een geïndexeerde lezing komen uit datzelfde beleid, dus Pi komt overeen met het hookgedrag van Claude Code; de richtlijn arriveert als een `<system-reminder source="syag">`-stuurbericht. Het vereist Pi 0.58.4 of nieuwer: eerdere versies laten een stuurbericht de rest van een parallelle batch tool-aanroepen overslaan. Het pakket wordt meegeleverd binnen de Syag-installatie, dus installeer Syag persistent (`uv tool install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` of `pipx install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"`, niet `uvx`), herstart Pi na installeren of upgraden, en verwijder het met `syag pi guard uninstall`. Alleen lokale bestandsdoelen worden geïnspecteerd; de hook heeft `syag` nodig op een absolute `PATH`-entry buiten het project, is begrensd tot een aanroep van twee seconden, 256 KiB-in/64 KiB-uit, en faalt open. Hetzelfde pakket laadt ook in [Oh My Pi](https://github.com/can1357/oh-my-pi): `omp plugin install "$(syag pi guard path)"`. Het geregistreerde pad bevat de Python-versie en venv, dus voer `syag pi guard install` opnieuw uit na het wijzigen van een van beide, en verwijder de oude entry met `pi remove <old path>`.

> Codex gebruikt `$syag` in plaats van `/syag`.

</details>

<details>
<summary><b>Optional extras</b> (install only what you need)</summary>

| Extra | What it adds | Install |
|---|---|---|
| `pdf` | PDF-extractie | `uv tool install "syag[pdf] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `office` | Ondersteuning voor `.docx` en `.xlsx` | `uv tool install "syag[office] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `google` | Google Sheets-rendering | `uv tool install "syag[google] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `video` | Video-/audiotranscriptie (faster-whisper + yt-dlp) | `uv tool install "syag[video] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `mcp` | MCP stdio-server | `uv tool install "syag[mcp] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `neo4j` | Ondersteuning voor pushen naar Neo4j | `uv tool install "syag[neo4j] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `falkordb` | Ondersteuning voor pushen naar FalkorDB | `uv tool install "syag[falkordb] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `svg` | SVG-graafexport | `uv tool install "syag[svg] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `leiden` | Leiden-communitydetectie (graspologic op Python < 3.13; native backend op 3.13+) | `uv tool install "syag[leiden] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `ollama` | Lokale inferentie met Ollama | `uv tool install "syag[ollama] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `openai` | OpenAI / OpenAI-compatibele API's | `uv tool install "syag[openai] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `gemini` | Google Gemini API | `uv tool install "syag[gemini] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `anthropic` | Anthropic Claude API (`--backend claude`, gebruikt `ANTHROPIC_API_KEY`) | `uv tool install "syag[anthropic] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `bedrock` | AWS Bedrock (gebruikt IAM, geen API-sleutel) | `uv tool install "syag[bedrock] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `azure` | Azure OpenAI Service (`--backend azure`, gebruikt `AZURE_OPENAI_API_KEY` + `AZURE_OPENAI_ENDPOINT`) | `uv tool install "syag[openai] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `sql` | SQL-schema-extractie | `uv tool install "syag[sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `postgres` | Live PostgreSQL-introspectie (`--postgres DSN`) | `uv tool install "syag[postgres] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `dm` | BYOND DreamMaker `.dm`/`.dme` AST-extractie (vereist mogelijk een C-compiler + `python3-dev` als er geen wheel bij je platform past) | `uv tool install "syag[dm] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `terraform` | Terraform / HCL `.tf`/`.tfvars`/`.hcl` AST-extractie | `uv tool install "syag[terraform] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `pascal` | Pascal / Delphi `.pas`/`.dpr`/`.dpk`/`.inc` AST-extractie (nauwkeurigere `calls`/`inherits`-verbindingen; valt terug op een regex-extractor bij afwezigheid) | `uv tool install "syag[pascal] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `ocaml` | OCaml `.ml`/`.mli` AST-extractie | `uv tool install "syag[ocaml] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `commonlisp` | Common Lisp `.lisp`/`.cl`/`.lsp`/`.asd` AST-extractie | `uv tool install "syag[commonlisp] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `robot` | Robot Framework `.robot`/`.resource`-extractie (suites, testcases, keywords, keyword-call- en resource-/library-importverbindingen) | `uv tool install "syag[robot] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `chinese` | Chinese query-segmentatie (jieba) | `uv tool install "syag[chinese] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `all` | Alles hierboven | `uv tool install "syag[all] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |

</details>

---

## Laat je assistent altijd de graaf gebruiken

Draai dit één keer in je project nadat je een graaf hebt gebouwd:

Draai `syag <platform> install` één keer in je project, bijvoorbeeld `syag claude install` of `syag codex install` (of `syag install --platform <name>`).

Dit schrijft een klein configuratiebestand dat je assistent vertelt om de kennisgraaf te raadplegen voor vragen over de codebase, met voorkeur voor afgebakende queries zoals `syag query "<question>"` boven het lezen van het volledige rapport of het grepen van ruwe bestanden.

- **Hook-platforms** (Claude Code, Gemini CLI): een hook vuurt automatisch af vóór zoek-achtige tool-aanroepen (en, op Claude Code, vóór het één voor één lezen van bronbestanden via de Read-/Glob-tools) en stuurt je assistent richting het graafpad.
- **Instructiebestand-platforms** (Codex, OpenCode, Cursor, enz.): persistente instructiebestanden (`AGENTS.md`, `.cursor/rules/`, enz.) bieden dezelfde query-first-richtlijn.

`GRAPH_REPORT.md` blijft beschikbaar voor een brede architectuurbeoordeling.

Precies welke bestanden elk platform schrijft (CodeBuddy's `CODEBUDDY.md` + `PreToolUse`-hooks, Codex's `AGENTS.md`, Kilo's native `.kilo`-plugin, Cursor's `alwaysApply`-regel, enzovoort) wordt behandeld in **[Always-on setup](../USER_GUIDE.md)**.

Om syag in één keer van alle platforms te verwijderen: `syag uninstall` (voeg `--purge` toe om ook `syag-out/` te verwijderen). Of gebruik het per-platform commando (bijv. `syag claude uninstall`).

### CLI-skills of MCP-instructies?

De instructies die door `syag install` worden geïnstalleerd en die bij een Syag MCP-verbinding worden meegeleverd, beschrijven verschillende manieren om een graaf te bevragen:

| Setup | Guidance to use | Query access |
|---|---|---|
| Lokale CLI en geïnstalleerde assistent-skill | De platforminstructies geschreven door `syag install` | Draai `syag query`, `syag path` en `syag explain` tegen de lokale graaf (standaard `syag-out/`). |
| Verbonden Syag MCP-server | De instructies van de verbinding en de tools die die server opsomt | Roep de opgesomde MCP-tools aan tegen de graaf die door die verbinding wordt geserveerd. Toolnamen en -beschrijvingen komen van de server. |

Beide moedigen afgebakende graafqueries aan vóór brede bronzoekopdrachten. Kies de instructies die passen bij de tools waar je assistent daadwerkelijk toegang toe heeft; geen van beide blokken stelt een universele voorrangsregel vast voor de instructiebestanden van je assistent. Als je beide integraties gebruikt, bepaal dan welke graaf elke bevraagt en kies één primair querypad in plaats van twee onvoorwaardelijke instructieblokken in `AGENTS.md` te kopiëren.

`syag install` installeert de lokale assistent-integratie; het brengt geen MCP-verbinding tot stand. Een MCP-client hoeft geen lokale CLI-queries uit te voeren om zijn verbonden server te gebruiken. Een lokaal gehoste server heeft nog steeds een eigen Syag-installatie en graaf nodig, terwijl een gehoste verbinding een graaf kan serveren die niet in de werkmap van de client aanwezig is. Als de verwachte tools ontbreken, controleer dan de relevante CLI-installatie of MCP-verbinding in plaats van de instructies van de andere opzet als uitwisselbaar te behandelen.

---

## Verbind je agent via MCP

Install the local MCP extra from the official source. Configure the client with the absolute path to the installed `syag-mcp` executable and `--graph /absolute/project/syag-out/graph.json`. No hosted account is required. For OpenCode 2.x, see the [release notes](https://github.com/TheHalfMoon/Syag/releases/tag/v0.1.0) and the local guide.

| Tool | Wat het doet |
|---|---|
| `query_graph` | Stel een vraag in gewone taal en krijg de relevante subgraaf terug |
| `shortest_path` | Traceer hoe twee nodes met elkaar verbonden zijn |
| `get_node` / `get_neighbors` | Zoek een node op en wat die raakt |
| `get_community` / `god_nodes` | Gedetecteerde clusters en de meest verbonden hubs |
| `get_section` | Lees een gelabelde regio van de graaf |
| `graph_stats` | Omvang, talen en de verdeling van verbindingen in de graaf |

De server stelt ook PR-tooling beschikbaar (`list_prs`, `get_pr_impact`, `triage_prs`) zodat je agent pull requests kan beoordelen met graafcontext.

---

## Wat er in het rapport staat

`GRAPH_REPORT.md` vat de meest verbonden componenten, subsystemen en belangrijkste paden samen voor een brede architectuurbeoordeling. Hoe de graaf wordt gebouwd en wat die bevat: **[How syag works](../USER_GUIDE.md)**.

---

## Welke bestanden het verwerkt: ~40 languages

syag parset ~40 programmeertalen lokaal met tree-sitter AST, en brengt documentatie, PDF's, afbeeldingen en audio/video in kaart via een optionele semantische verwerkingsslag. Volledige lijst: **[Supported inputs](../USER_GUIDE.md)**.

---

## Veelgebruikte commando's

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

Zie de [volledige commandoreferentie](#full-command-reference) hieronder.

---

## Bestanden negeren

syag respecteert `.gitignore` en ondersteunt `--exclude`-patronen en een project-`.syagignore`. Details: **[Configuration](../USER_GUIDE.md)**.

## Projectconfiguratie

Maak een `.syagrc` in de scan-root voor instellingen die bij het project horen in plaats van bij één run. Eén `key=value` per regel; regels die met `#` beginnen zijn commentaar.

**Dubbelzinnige extensies.** Sommige extensies betekenen in verschillende projecten verschillende talen: `.inc` is PHP op pfSense, Pascal in een Delphi-boom, SQL of assembly elders; `.h` is C of C++; `.m` is Objective-C of MATLAB. syag moet één globale standaard kiezen, en wanneer het verkeerd kiest faalt het bestand niet: het wordt als de verkeerde taal geparset en levert een handvol toevallige nodes op, zodat de graaf gevuld lijkt terwijl de echte symbolen ontbreken. Verklaar wat de extensie in jouw repo betekent:

```
# .syagrc
# A language name:
language.inc=php
# Or an extension syag already knows:
language.tpl=.ts
# Baked into the git hooks (see Team setup):
viz_node_limit=0
```

De verklaring stroomt door classificatie, extractorselectie, grammatica en resolutie, imports, `syag watch` en de AST-cache (een bestand dat onder een andere taal opnieuw wordt geparset hergebruikt nooit de oude entry), en dezelfde `.syagrc` wordt gelezen door `extract`, `update`, de hooks, de MCP-server en de `/syag`-skill. Een typefout wordt één keer op stderr gemeld en de scan gaat verder met de standaardwaarden. Hoe verklaringen samenwerken met caching, incrementele herbouw en import-resolutie: **[Configuration](../USER_GUIDE.md)**.

---

## Teamopzet

Commit of deel de graaf zodat je hele team dezelfde context bevraagt, en beoordeel pull requests met graafcontext. Zie **[Share context with your team](../USER_GUIDE.md)** en **[Review pull requests](../USER_GUIDE.md)**.

---

## De graaf rechtstreeks gebruiken

Naast je AI-assistent kun je `graph.json` rechtstreeks vanaf de CLI bevragen met `syag query`, `syag path` en `syag explain`. Een naam die op meerdere nodes past wordt geweigerd met de kandidaten erbij vermeld in plaats van geraden. Scripts kunnen de uitkomst uit de exitcode aflezen: `0` een antwoord, `3` een dubbelzinnige naam, `4` geen overeenkomende node. Zie **[Ask better graph questions](../USER_GUIDE.md)** en de **[query reference](../USER_GUIDE.md)**.

---

## Omgevingsvariabelen

Backends, API-sleutels, hookgedrag en afstemming worden geregeld via omgevingsvariabelen. Volledige tabel: **[Configuration](../USER_GUIDE.md)**.

---

## Privacy

- **Codebestanden**: lokaal verwerkt via tree-sitter. Niets verlaat je machine. Een corpus met alleen code vereist geen API-sleutel: `syag extract` draait volledig offline. In een gemengde repo voeg je `--code-only` toe om alleen de code te indexeren en de documentatie/PDF's/afbeeldingen over te slaan die anders een LLM nodig zouden hebben.
- **Video / audio**: lokaal getranscribeerd met faster-whisper. Niets verlaat je machine.
- **Documentatie, PDF's, afbeeldingen**: verstuurd naar je AI-assistent voor semantische extractie (via de `/syag`-skill, met welk model je IDE-sessie ook draait). Headless `syag extract` vereist `GEMINI_API_KEY` / `GOOGLE_API_KEY` (Gemini), `MOONSHOT_API_KEY` (Kimi), `ANTHROPIC_API_KEY` (Claude), `OPENAI_API_KEY` (OpenAI), `DEEPSEEK_API_KEY` (DeepSeek), een draaiende Ollama-instantie (`OLLAMA_BASE_URL`), AWS-credentials via de standaard provider chain (Bedrock - geen API-sleutel nodig, gebruikt IAM), of de `claude` CLI-binary (Claude Code - geen API-sleutel nodig, gebruikt je Claude-abonnement). De `--dedup-llm`-flag gebruikt dezelfde sleutel.
- **Dataresidentie**: `syag extract` detecteert automatisch welke provider te gebruiken op basis van welke API-sleutel is ingesteld (prioriteit: Gemini → Kimi → Claude → OpenAI → DeepSeek → Azure → Bedrock → Ollama). Voor code met dataresidentie-eisen gebruik je `--backend ollama` (volledig lokaal) of geef je een expliciete `--backend`-flag mee. Kimi (`MOONSHOT_API_KEY`) routeert naar Moonshot AI-servers in China.
- **Geen telemetrie**, geen gebruiksregistratie, geen analytics.
- **Query-logging**: elke aanroep van `syag query`, `syag path`, `syag explain` en MCP `query_graph` wordt gelogd naar `~/.cache/syag-queries.log` in JSON Lines-formaat (tijdstempel, vraag, corpus, teruggegeven nodes, duur). Volledige subgraaf-antwoorden worden standaard **niet** opgeslagen. Stel `SYAG_QUERY_LOG_DISABLE=1` in om je af te melden, of `SYAG_QUERY_LOG=/dev/null` om het stil te zetten zonder het codepad uit te schakelen.

---

## Troubleshooting

Veelvoorkomende installatie- en extractieproblemen en hun oplossingen: **[Troubleshooting](../USER_GUIDE.md)**.

---

## Volledige commandoreferentie

Elk commando en elke flag, met voorbeelden: **[CLI reference](../USER_GUIDE.md)**.

---

## Reference additions

See [the full technical reference](../REFERENCE.md) for additional labeling limits, query configuration, the latest CLI options and examples. Hosted features are outside the local release. The original translated technical material is adapted from the licensed donor; native-language review is pending. The bare install command defaults to Claude Code; select your platform explicitly. Set SYAG_BACKEND=none for deterministic code-only use, because a backend can be auto-detected. Prefer the local guide for the current tested workflow.
