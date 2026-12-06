# Syag — Kom hurtigt i gang

Syag omdanner lokal kildekode og dokumenter til en søgbar vidensgraf for udviklere og kodeassistenter.

## Installation

Installer Git og uv. Pakken er endnu ikke udgivet på PyPI; brug den officielle kilde.

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"
syag --help
~~~

## Lokal analyse

Indstil backend til none i projektmappen. Kodeanalyse kræver derefter ingen model eller betalt API.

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

## Søgning og integration

Erstat funktionsnavnene med navne fra dit projekt, og vælg kun den relevante integration. Kontrollér resultaterne.

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## Mere information

Lokal Ollama kan konfigureres til dokumenter. Den fulde vejledning dækker MCP, eksport, opdateringer og privatliv. Websted og hostet tjeneste er ikke med i denne udgave.

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)

---

## Hvad den gør

Hvad du får ud af kassen:

| Funktion | Hvad du får |
|---|---|
| **Mest forbundne komponenter** | Begreberne, som alt flyder igennem — grafens hubs (også kaldet *god nodes*) |
| **Delsystemer** | Grafen opdelt i sammenhængende grupper (Leiden *fællesskaber*), hver med en LLM-fri etiket |
| **Links på tværs af filer** | `calls` / `imports` / `inherits` / `mixes_in` opløst på tværs af ~40 sprog via tree-sitter AST |
| **Query, path, explain** | Stil et spørgsmål, spor stien mellem to ting, eller forklar ét begreb, alt sammen mod `graph.json` |
| **Begrundelse + dokumentreferencer** | `# NOTE:` / `# WHY:`-kommentarer og ADR/RFC-citater bliver førsteklasses knuder forbundet til koden |
| **Ud over kode** | Dokumenter, PDF-filer, billeder og video/lyd kortlægges alle ind i samme graf |
| **Lokalt først** | Kode parses lokalt med tree-sitter (ingen LLM, intet forlader din maskine); kun den semantiske gennemgang af dokumenter/medier kalder en backend, og kun hvis du konfigurerer en |

---

## Hvornår du skal gribe til Syag

Grib til grafen, når du har brug for at forstå en kodebase, ikke bare læse den igennem:

| Situation | Hvad du spørger Syag om |
|---|---|
| At komme ind i et ukendt projekt | "Forklar, hvordan hovedkomponenterne hænger sammen." |
| At ændre en delt komponent | "Spor dens kaldere og afhængigheder." |
| At undersøge en bug | "Vis stien mellem dette slutpunkt og lagringen." |
| At vende tilbage til tidligere arbejde | "Find de relevante designbeslutninger og noter." |

---

## Forudsætninger

| Krav | Minimum | Tjek | Installér |
|---|---|---|---|
| Python | 3.11.5–3.14 | `python --version` | [python.org](https://www.python.org/downloads/) |
| uv *(anbefalet)* | enhver | `uv --version` | `curl -LsSf https://astral.sh/uv/install.sh \| sh` |
| pipx *(alternativ)* | enhver | `pipx --version` | `pip install pipx` |

**macOS hurtig installation (Homebrew):**
```bash
brew install python@3.12 uv
```

**Windows hurtig installation:**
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

Kør derefter `syag install` én gang. Den registrerer, hvilken assistent du kører, og registrerer skillet, så der ikke er nogen opsætning pr. assistent. Åbn din AI-assistent, og skriv `/syag .`

For at installere assistent-skillet i det aktuelle repository i stedet for din
brugerprofil skal du tilføje `--project`:

```bash
syag install --project
syag install --project --platform codex
```

Projektafgrænsede installationer skrives under den aktuelle mappe, for eksempel
`.claude/skills/syag/SKILL.md` eller `.agents/skills/syag/SKILL.md` (plus en
`references/`-sidecar, som skillet indlæser efter behov), og
udskriver et `git add`-hint for filer, der kan committes.
Kommandoer pr. platform, der understøtter projektafgrænsede installationer, accepterer samme flag,
for eksempel `syag claude install --project` eller `syag codex install --project`.

> [!TIP]
> Støder du på `command not found`, et `pip`-problem på Mac/Windows, PowerShell-citering, `uvx`-brug, PATH-særheder med git-hooks eller strict mode? Se **[Installation](../USER_GUIDE.md)** og **[Fejlfinding](../USER_GUIDE.md)**.

<details>
<summary><b>Vælg din platform</b> (20+ assistenter, klik for at udvide)</summary>

| Platform | Installationskommando |
|----------|----------------|
| Claude Code (Linux/Mac) | `syag install` |
| Claude Code (Windows) | `syag install` (registreres automatisk) eller `syag install --platform windows` |
| CodeBuddy | `syag install --platform codebuddy` |
| Codex | `syag install --platform codex` (kald med `$syag`) |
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
| Agent Skills (på tværs af frameworks) | `syag install --platform agents` (alias `--platform skills`) |
| Kiro IDE/CLI | `syag kiro install` |
| Pi coding agent | `syag install --platform pi`, plus `syag pi guard install` for den indbyggede guard |
| Cursor | `syag cursor install` |
| Devin CLI | `syag devin install` |
| Google Antigravity | `syag antigravity install` |

Codex-brugere skal også have `multi_agent = true` under `[features]` i `~/.codex/config.toml` for parallel ekstraktion. CodeBuddy bruger samme Agent-værktøj og PreToolUse-hookmekanisme som Claude Code. Factory Droid bruger `Task`-værktøjet til parallel afsendelse af subagenter. OpenClaw og Aider bruger sekventiel ekstraktion (understøttelse af parallelle agenter er stadig tidlig på disse platforme). Trae bruger Agent-værktøjet til parallel afsendelse af subagenter og understøtter **ikke** `PreToolUse`-hooks, så AGENTS.md er den altid aktive mekanisme.

`--platform agents` (alias `--platform skills`) retter sig mod de generiske placeringer for [Agent-Skills](https://github.com/anthropics/skills) på tværs af frameworks: specifikationens brugerglobale `~/.agents/skills/` (læses af `npx skills` og specifikationskonforme frameworks) for en global installation, og `./.agents/skills/` for en projektinstallation (`--project`). Det blotte `syag install` forbliver enkeltplatform (Claude Code) med vilje: brug den navngivne `agents`-platform, når du ønsker, at skillet skal kunne opdages af ethvert framework, der læser `.agents/skills`.

Pi har ingen `PreToolUse`-hook, så `syag pi guard install` registrerer en indbygget Pi-udvidelse (via Pis egen `pi install <package directory>`), der kører den installerede `syag hook-guard` før Pis `read`-, `grep`-, `find`- og søgeagtige `bash`-kald. Beslutninger om frisk/forældet graf og `SYAG_HOOK_STRICT=1`-afvisningen af indekseret læsning én gang pr. session kommer fra samme politik, så Pi matcher Claude Codes hook-adfærd; vejledning ankommer som en `<system-reminder source="syag">`-styringsbesked. Den kræver Pi 0.58.4 eller nyere: tidligere versioner lader en styringsbesked springe resten af en parallel værktøjskaldsbatch over. Pakken leveres inde i Syag-installationen, så installér Syag vedvarende (`uv tool install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` eller `pipx install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"`, ikke `uvx`), genstart Pi efter installation eller opgradering, og fjern den med `syag pi guard uninstall`. Kun lokale filmål inspiceres; hooken kræver `syag` på en absolut `PATH`-post uden for projektet, er afgrænset til et to-sekunders kald på 256 KiB-ind/64 KiB-ud og fejler åbent. Den samme pakke indlæses også i [Oh My Pi](https://github.com/can1357/oh-my-pi): `omp plugin install "$(syag pi guard path)"`. Den registrerede sti indeholder Python-versionen og venv'et, så kør `syag pi guard install` igen efter at have ændret en af dem, og fjern den gamle post med `pi remove <old path>`.

> Codex bruger `$syag` i stedet for `/syag`.

</details>

<details>
<summary><b>Valgfrie ekstraer</b> (installér kun det, du har brug for)</summary>

| Ekstra | Hvad det tilføjer | Installér |
|---|---|---|
| `pdf` | PDF-ekstraktion | `uv tool install "syag[pdf] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `office` | Understøttelse af `.docx` og `.xlsx` | `uv tool install "syag[office] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `google` | Rendering af Google Sheets | `uv tool install "syag[google] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `video` | Transskribering af video/lyd (faster-whisper + yt-dlp) | `uv tool install "syag[video] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `mcp` | MCP stdio-server | `uv tool install "syag[mcp] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `neo4j` | Understøttelse af push til Neo4j | `uv tool install "syag[neo4j] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `falkordb` | Understøttelse af push til FalkorDB | `uv tool install "syag[falkordb] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `svg` | SVG-grafeksport | `uv tool install "syag[svg] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `leiden` | Leiden-fællesskabsdetektering (graspologic på Python < 3.13; indbygget backend på 3.13+) | `uv tool install "syag[leiden] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `ollama` | Lokal inferens med Ollama | `uv tool install "syag[ollama] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `openai` | OpenAI / OpenAI-kompatible API'er | `uv tool install "syag[openai] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `gemini` | Google Gemini API | `uv tool install "syag[gemini] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `anthropic` | Anthropic Claude API (`--backend claude`, bruger `ANTHROPIC_API_KEY`) | `uv tool install "syag[anthropic] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `bedrock` | AWS Bedrock (bruger IAM, ingen API-nøgle) | `uv tool install "syag[bedrock] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `azure` | Azure OpenAI Service (`--backend azure`, bruger `AZURE_OPENAI_API_KEY` + `AZURE_OPENAI_ENDPOINT`) | `uv tool install "syag[openai] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `sql` | Ekstraktion af SQL-skema | `uv tool install "syag[sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `postgres` | Live-introspektion af PostgreSQL (`--postgres DSN`) | `uv tool install "syag[postgres] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `dm` | BYOND DreamMaker `.dm`/`.dme` AST-ekstraktion (kan kræve en C-compiler + `python3-dev`, hvis intet wheel matcher din platform) | `uv tool install "syag[dm] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `terraform` | Terraform / HCL `.tf`/`.tfvars`/`.hcl` AST-ekstraktion | `uv tool install "syag[terraform] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `pascal` | Pascal / Delphi `.pas`/`.dpr`/`.dpk`/`.inc` AST-ekstraktion (mere præcise `calls`/`inherits`-kanter; falder tilbage til en regex-ekstraktor, når den mangler) | `uv tool install "syag[pascal] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `ocaml` | OCaml `.ml`/`.mli` AST-ekstraktion | `uv tool install "syag[ocaml] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `commonlisp` | Common Lisp `.lisp`/`.cl`/`.lsp`/`.asd` AST-ekstraktion | `uv tool install "syag[commonlisp] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `robot` | Robot Framework `.robot`/`.resource`-ekstraktion (suites, testcases, nøgleord, kanter for nøgleordskald og ressource-/biblioteksimport) | `uv tool install "syag[robot] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `chinese` | Kinesisk forespørgselssegmentering (jieba) | `uv tool install "syag[chinese] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `all` | Alt ovenstående | `uv tool install "syag[all] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |

</details>

---

## Få din assistent til altid at bruge grafen

Kør dette én gang i dit projekt, efter du har bygget en graf:

Kør `syag <platform> install` én gang i dit projekt, for eksempel `syag claude install` eller `syag codex install` (eller `syag install --platform <name>`).

Dette skriver en lille konfigurationsfil, der fortæller din assistent, at den skal konsultere vidensgrafen ved spørgsmål om kodebasen, og foretrække afgrænsede forespørgsler som `syag query "<question>"` frem for at læse hele rapporten eller greppe rå filer.

- **Hook-platforme** (Claude Code, Gemini CLI): en hook udløses automatisk før søgeagtige værktøjskald (og, på Claude Code, før kildefiler læses én ad gangen via Read/Glob-værktøjerne) og skubber din assistent mod grafstien.
- **Instruktionsfilplatforme** (Codex, OpenCode, Cursor osv.): vedvarende instruktionsfiler (`AGENTS.md`, `.cursor/rules/` osv.) giver den samme forespørgsel-først-vejledning.

`GRAPH_REPORT.md` er stadig tilgængelig til bred arkitekturgennemgang.

Præcis hvilke filer hver platform skriver (CodeBuddys `CODEBUDDY.md` + `PreToolUse`-hooks, Codex' `AGENTS.md`, Kilos indbyggede `.kilo`-plugin, Cursors `alwaysApply`-regel osv.) er dækket i **[Altid aktiv-opsætning](../USER_GUIDE.md)**.

For at fjerne syag fra alle platforme på én gang: `syag uninstall` (tilføj `--purge` for også at slette `syag-out/`). Eller brug kommandoen pr. platform (f.eks. `syag claude uninstall`).

### CLI-skills eller MCP-instruktioner?

Instruktionerne, der installeres af `syag install`, og dem, der følger med en Syag MCP-forbindelse, beskriver forskellige måder at forespørge en graf på:

| Opsætning | Vejledning, der skal bruges | Forespørgselsadgang |
|---|---|---|
| Lokal CLI og installeret assistent-skill | Platformsinstruktionerne skrevet af `syag install` | Kør `syag query`, `syag path` og `syag explain` mod den lokale graf (`syag-out/` som standard). |
| Forbundet Syag MCP-server | Forbindelsens instruktioner og de værktøjer, som den server angiver | Kald de angivne MCP-værktøjer mod den graf, som den forbindelse serverer. Værktøjsnavne og -beskrivelser kommer fra serveren. |

Begge opfordrer til afgrænsede grafforespørgsler før brede kildesøgninger. Vælg de instruktioner, der matcher de værktøjer, din assistent faktisk kan tilgå; ingen af blokkene etablerer en universel forrangsregel for din assistents instruktionsfiler. Hvis du bruger begge integrationer, så identificér hvilken graf hver forespørger, og vælg en primær forespørgselssti i stedet for at kopiere to ubetingede instruktionsblokke ind i `AGENTS.md`.

`syag install` installerer den lokale assistent-integration; den etablerer ikke en MCP-forbindelse. En MCP-klient behøver ikke at køre lokale CLI-forespørgsler for at bruge sin forbundne server. En lokalt hostet server har stadig brug for sin egen Syag-installation og graf, mens en hostet forbindelse kan servere en graf, der ikke findes i klientens arbejdsmappe. Hvis de forventede værktøjer mangler, så tjek den relevante CLI-installation eller MCP-forbindelse i stedet for at behandle den anden opsætnings instruktioner som udskiftelige.

---

## Forbind din agent via MCP

Install the local MCP extra from the official source. Configure the client with the absolute path to the installed `syag-mcp` executable and `--graph /absolute/project/syag-out/graph.json`. No hosted account is required. For OpenCode 2.x, see the [release notes](https://github.com/TheHalfMoon/Syag/releases/tag/v0.1.0) and the local guide.

| Værktøj | Hvad det gør |
|---|---|
| `query_graph` | Stil et spørgsmål i almindeligt sprog, og få den relevante delgraf tilbage |
| `shortest_path` | Spor, hvordan to knuder hænger sammen |
| `get_node` / `get_neighbors` | Slå en knude op, og hvad den rører ved |
| `get_community` / `god_nodes` | Detekterede klynger og de mest forbundne hubs |
| `get_section` | Læs en mærket region af grafen |
| `graph_stats` | Grafens størrelse, sprog og kantfordeling |

Serveren eksponerer også PR-værktøjer (`list_prs`, `get_pr_impact`, `triage_prs`), så din agent kan gennemgå pull requests med grafkontekst.

---

## Hvad der er i rapporten

`GRAPH_REPORT.md` opsummerer de mest forbundne komponenter, delsystemerne og nøglestierne til bred arkitekturgennemgang. Hvordan grafen bygges, og hvad den indeholder: **[Sådan virker syag](../USER_GUIDE.md)**.

---

## Hvilke filer den håndterer: ~40 sprog

syag parser ~40 programmeringssprog lokalt med tree-sitter AST og kortlægger dokumenter, PDF-filer, billeder og lyd/video gennem en valgfri semantisk gennemgang. Fuld liste: **[Understøttede input](../USER_GUIDE.md)**.

---

## Almindelige kommandoer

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

Se den [fulde kommandoreference](#fuld-kommandoreference) nedenfor.

---

## Ignorering af filer

syag respekterer `.gitignore` og understøtter `--exclude`-mønstre og en projekt-`.syagignore`. Detaljer: **[Konfiguration](../USER_GUIDE.md)**.

## Projektkonfiguration

Opret en `.syagrc` i scan-roden til indstillinger, der hører til projektet frem for til en enkelt kørsel. Ét `key=value` pr. linje; linjer, der begynder med `#`, er kommentarer.

**Tvetydige filendelser.** Nogle filendelser betyder forskellige sprog i forskellige projekter: `.inc` er PHP på pfSense, Pascal i et Delphi-træ, SQL eller assembly andre steder; `.h` er C eller C++; `.m` er Objective-C eller MATLAB. syag er nødt til at vælge én global standard, og når den vælger forkert, fejler filen ikke: den parses som det forkerte sprog og giver en håndfuld tilfældige knuder, så grafen ser befolket ud, mens de rigtige symboler mangler. Erklær, hvad filendelsen betyder i dit repo:

```
# .syagrc
# A language name:
language.inc=php
# Or an extension syag already knows:
language.tpl=.ts
# Baked into the git hooks (see Team setup):
viz_node_limit=0
```

Erklæringen flyder gennem klassificering, valg af ekstraktor, grammatik og resolution, imports, `syag watch` og AST-cachen (en fil, der genparses under et andet sprog, genbruger aldrig den gamle post), og den samme `.syagrc` læses af `extract`, `update`, hooksene, MCP-serveren og `/syag`-skillet. En tastefejl rapporteres én gang på stderr, og scanningen fortsætter med standarderne. Hvordan erklæringer interagerer med caching, inkrementelle genopbygninger og import-resolution: **[Konfiguration](../USER_GUIDE.md)**.

---

## Teamopsætning

Commit eller del grafen, så hele dit team forespørger mod den samme kontekst, og gennemgå pull requests med grafkontekst. Se **[Del kontekst med dit team](../USER_GUIDE.md)** og **[Gennemgå pull requests](../USER_GUIDE.md)**.

---

## Brug af grafen direkte

Ud over din AI-assistent kan du forespørge `graph.json` direkte fra CLI'en med `syag query`, `syag path` og `syag explain`. Et navn, der matcher flere knuder, afvises med kandidaterne angivet frem for gættet. Scripts kan læse resultatet fra exit-koden: `0` et svar, `3` et tvetydigt navn, `4` ingen matchende knude. Se **[Stil bedre grafspørgsmål](../USER_GUIDE.md)** og **[forespørgselsreferencen](../USER_GUIDE.md)**.

---

## Miljøvariabler

Backends, API-nøgler, hook-adfærd og tuning styres af miljøvariabler. Fuld tabel: **[Konfiguration](../USER_GUIDE.md)**.

---

## Privatliv

- **Kodefiler**: behandles lokalt via tree-sitter. Intet forlader din maskine. Et korpus med kun kode kræver ingen API-nøgle: `syag extract` kører fuldt offline. På et blandet repo skal du tilføje `--code-only` for kun at indeksere koden og springe de dokumenter/PDF-filer/billeder over, der ellers ville kræve en LLM.
- **Video / lyd**: transskriberes lokalt med faster-whisper. Intet forlader din maskine.
- **Dokumenter, PDF-filer, billeder**: sendes til din AI-assistent til semantisk ekstraktion (via `/syag`-skillet, med den model, din IDE-session kører). Headless `syag extract` kræver `GEMINI_API_KEY` / `GOOGLE_API_KEY` (Gemini), `MOONSHOT_API_KEY` (Kimi), `ANTHROPIC_API_KEY` (Claude), `OPENAI_API_KEY` (OpenAI), `DEEPSEEK_API_KEY` (DeepSeek), en kørende Ollama-instans (`OLLAMA_BASE_URL`), AWS-legitimationsoplysninger via den standardmæssige provider-kæde (Bedrock, ingen API-nøgle nødvendig, bruger IAM), eller `claude`-CLI-binæren (Claude Code, ingen API-nøgle nødvendig, bruger dit Claude-abonnement). Flaget `--dedup-llm` bruger den samme nøgle.
- **Dataophold**: `syag extract` registrerer automatisk, hvilken provider der skal bruges, baseret på hvilken API-nøgle der er sat (prioritet: Gemini → Kimi → Claude → OpenAI → DeepSeek → Azure → Bedrock → Ollama). Til kode med krav om dataophold skal du bruge `--backend ollama` (fuldt lokal) eller angive et eksplicit `--backend`-flag. Kimi (`MOONSHOT_API_KEY`) ruter til Moonshot AI-servere i Kina.
- **Ingen telemetri**, ingen brugssporing, ingen analyse.
- **Forespørgselslogning**: hvert `syag query`-, `syag path`-, `syag explain`- og MCP `query_graph`-kald logges til `~/.cache/syag-queries.log` i JSON Lines-format (tidsstempel, spørgsmål, korpus, returnerede knuder, varighed). Fulde delgraf-svar gemmes **ikke** som standard. Sæt `SYAG_QUERY_LOG_DISABLE=1` for at fravælge, eller `SYAG_QUERY_LOG=/dev/null` for at dæmpe uden at deaktivere kodestien.

---

## Fejlfinding

Almindelige installations- og ekstraktionsproblemer og deres løsninger: **[Fejlfinding](../USER_GUIDE.md)**.

---

## Fuld kommandoreference

Hver kommando og hvert flag, med eksempler: **[CLI-reference](../USER_GUIDE.md)**.

---

## Reference additions

See [the full technical reference](../REFERENCE.md) for additional labeling limits, query configuration, the latest CLI options and examples. Hosted features are outside the local release. The original translated technical material is adapted from the licensed donor; native-language review is pending. The bare install command defaults to Claude Code; select your platform explicitly. Set SYAG_BACKEND=none for deterministic code-only use, because a backend can be auto-detected. Prefer the local guide for the current tested workflow.
