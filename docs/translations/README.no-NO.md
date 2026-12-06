# Syag — Hurtigstart

Syag gjør lokal kildekode og dokumenter om til en søkbar kunnskapsgraf for utviklere og kodeassistenter.

## Installasjon

Installer Git og uv. Pakken er ikke publisert på PyPI ennå; bruk den offisielle kilden.

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"
syag --help
~~~

## Lokal analyse

Sett backend til none i prosjektmappen. Kodeanalyse krever da ingen modell eller betalt API.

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

## Søk og integrasjon

Bytt ut funksjonsnavnene med navn fra prosjektet, og velg bare nødvendig integrasjon. Kontroller resultatene.

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## Mer informasjon

Lokal Ollama kan konfigureres for dokumenter. Den fullstendige veiledningen dekker MCP, eksport, oppdateringer og personvern. Nettsted og driftet tjeneste er ikke inkludert ennå.

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)

---

## Hva den gjør

Hva du får ut av boksen:

| Funksjon | Hva du får |
|---|---|
| **Mest tilkoblede komponenter** | Konseptene som alt flyter gjennom — grafens hubber (også kalt *god nodes*) |
| **Delsystemer** | Grafen delt opp i sammenhengende grupper (Leiden *fellesskap*), hver med en LLM-fri etikett |
| **Lenker på tvers av filer** | `calls` / `imports` / `inherits` / `mixes_in` løst opp på tvers av ~40 språk via tree-sitter AST |
| **Query, path, explain** | Still et spørsmål, spor stien mellom to ting, eller forklar ett konsept, alt mot `graph.json` |
| **Begrunnelse + dokumentreferanser** | `# NOTE:` / `# WHY:`-kommentarer og ADR/RFC-sitater blir førsteklasses noder koblet til koden |
| **Utover kode** | Dokumenter, PDF-filer, bilder og video/lyd kartlegges alle inn i samme graf |
| **Lokalt først** | Kode parses lokalt med tree-sitter (ingen LLM, ingenting forlater maskinen din); kun den semantiske gjennomgangen av dokumenter/medier kaller en backend, og kun hvis du konfigurerer en |

---

## Når du bør gripe til Syag

Grip til grafen når du trenger å forstå en kodebase, ikke bare lese gjennom den:

| Situasjon | Hva du spør Syag om |
|---|---|
| Å komme inn i et ukjent prosjekt | "Forklar hvordan hovedkomponentene henger sammen." |
| Å endre en delt komponent | "Spor kallerne og avhengighetene dens." |
| Å undersøke en bug | "Vis stien mellom dette endepunktet og lagringen." |
| Å gå tilbake til tidligere arbeid | "Finn de relevante designbeslutningene og notatene." |

---

## Forutsetninger

| Krav | Minimum | Sjekk | Installer |
|---|---|---|---|
| Python | 3.11.5–3.14 | `python --version` | [python.org](https://www.python.org/downloads/) |
| uv *(anbefalt)* | hvilken som helst | `uv --version` | `curl -LsSf https://astral.sh/uv/install.sh \| sh` |
| pipx *(alternativ)* | hvilken som helst | `pipx --version` | `pip install pipx` |

**macOS rask installasjon (Homebrew):**
```bash
brew install python@3.12 uv
```

**Windows rask installasjon:**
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

Kjør deretter `syag install` én gang. Den oppdager hvilken assistent du kjører og registrerer ferdigheten, så det finnes ingen oppsett per assistent. Åpne AI-assistenten din og skriv `/syag .`

For å installere assistentferdigheten i det gjeldende repositoriet i stedet for
brukerprofilen din, legg til `--project`:

```bash
syag install --project
syag install --project --platform codex
```

Prosjektavgrensede installasjoner skrives under den gjeldende katalogen, for eksempel
`.claude/skills/syag/SKILL.md` eller `.agents/skills/syag/SKILL.md` (pluss en
`references/`-sidecar som ferdigheten laster ved behov), og
skriver ut et `git add`-hint for filer som kan committes.
Kommandoer per plattform som støtter prosjektavgrensede installasjoner, godtar samme flagg,
for eksempel `syag claude install --project` eller `syag codex install --project`.

> [!TIP]
> Støter du på `command not found`, et `pip`-problem på Mac/Windows, PowerShell-siteringer, `uvx`-bruk, PATH-særtrekk med git-hooks eller strict mode? Se **[Installasjon](../USER_GUIDE.md)** og **[Feilsøking](../USER_GUIDE.md)**.

<details>
<summary><b>Velg plattformen din</b> (20+ assistenter, klikk for å utvide)</summary>

| Plattform | Installasjonskommando |
|----------|----------------|
| Claude Code (Linux/Mac) | `syag install` |
| Claude Code (Windows) | `syag install` (oppdages automatisk) eller `syag install --platform windows` |
| CodeBuddy | `syag install --platform codebuddy` |
| Codex | `syag install --platform codex` (kall med `$syag`) |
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
| Agent Skills (på tvers av rammeverk) | `syag install --platform agents` (alias `--platform skills`) |
| Kiro IDE/CLI | `syag kiro install` |
| Pi coding agent | `syag install --platform pi`, pluss `syag pi guard install` for den innebygde vakten |
| Cursor | `syag cursor install` |
| Devin CLI | `syag devin install` |
| Google Antigravity | `syag antigravity install` |

Codex-brukere trenger også `multi_agent = true` under `[features]` i `~/.codex/config.toml` for parallell ekstraksjon. CodeBuddy bruker samme Agent-verktøy og PreToolUse-hookmekanisme som Claude Code. Factory Droid bruker `Task`-verktøyet for parallell utsending av subagenter. OpenClaw og Aider bruker sekvensiell ekstraksjon (støtte for parallelle agenter er fortsatt tidlig på disse plattformene). Trae bruker Agent-verktøyet for parallell utsending av subagenter og støtter **ikke** `PreToolUse`-hooks, så AGENTS.md er den alltid-på-mekanismen.

`--platform agents` (alias `--platform skills`) retter seg mot de generiske plasseringene for [Agent-Skills](https://github.com/anthropics/skills) på tvers av rammeverk: spesifikasjonens brukerglobale `~/.agents/skills/` (leses av `npx skills` og spesifikasjonskonforme rammeverk) for en global installasjon, og `./.agents/skills/` for en prosjektinstallasjon (`--project`). Det bare `syag install` forblir enkeltplattform (Claude Code) med vilje: bruk den navngitte `agents`-plattformen når du vil at ferdigheten skal kunne oppdages av ethvert rammeverk som leser `.agents/skills`.

Pi har ingen `PreToolUse`-hook, så `syag pi guard install` registrerer en innebygd Pi-utvidelse (via Pis egen `pi install <package directory>`) som kjører den installerte `syag hook-guard` før Pis `read`-, `grep`-, `find`- og søkelignende `bash`-kall. Beslutninger om fersk/foreldet graf og den `SYAG_HOOK_STRICT=1` én-gang-per-økt-nektelsen av indekserte lesinger kommer fra den samme policyen, så Pi matcher Claude Codes hook-atferd; veiledning ankommer som en `<system-reminder source="syag">`-styringsmelding. Den trenger Pi 0.58.4 eller nyere: tidligere versjoner lot en styringsmelding hoppe over resten av en parallell verktøykallsbatch. Pakken leveres inne i Syag-installasjonen, så installer Syag vedvarende (`uv tool install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` eller `pipx install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"`, ikke `uvx`), start Pi på nytt etter installasjon eller oppgradering, og fjern den med `syag pi guard uninstall`. Kun lokale filmål inspiseres; hooken trenger `syag` på en absolutt `PATH`-oppføring utenfor prosjektet, er begrenset til et to-sekunders, 256 KiB-inn/64 KiB-ut-kall, og feiler åpent. Den samme pakken laster også i [Oh My Pi](https://github.com/can1357/oh-my-pi): `omp plugin install "$(syag pi guard path)"`. Den registrerte stien inneholder Python-versjonen og venv-en, så kjør `syag pi guard install` på nytt etter at du har endret en av dem, og fjern den gamle oppføringen med `pi remove <old path>`.

> Codex bruker `$syag` i stedet for `/syag`.

</details>

<details>
<summary><b>Valgfrie ekstraer</b> (installer bare det du trenger)</summary>

| Ekstra | Hva det legger til | Installer |
|---|---|---|
| `pdf` | PDF-ekstraksjon | `uv tool install "syag[pdf] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `office` | Støtte for `.docx` og `.xlsx` | `uv tool install "syag[office] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `google` | Rendering av Google Sheets | `uv tool install "syag[google] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `video` | Transkribering av video/lyd (faster-whisper + yt-dlp) | `uv tool install "syag[video] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `mcp` | MCP stdio-server | `uv tool install "syag[mcp] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `neo4j` | Støtte for push til Neo4j | `uv tool install "syag[neo4j] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `falkordb` | Støtte for push til FalkorDB | `uv tool install "syag[falkordb] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `svg` | SVG-grafeksport | `uv tool install "syag[svg] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `leiden` | Leiden-fellesskapsdetektering (graspologic på Python < 3.13; innebygd backend på 3.13+) | `uv tool install "syag[leiden] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `ollama` | Lokal inferens med Ollama | `uv tool install "syag[ollama] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `openai` | OpenAI / OpenAI-kompatible API-er | `uv tool install "syag[openai] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `gemini` | Google Gemini API | `uv tool install "syag[gemini] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `anthropic` | Anthropic Claude API (`--backend claude`, bruker `ANTHROPIC_API_KEY`) | `uv tool install "syag[anthropic] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `bedrock` | AWS Bedrock (bruker IAM, ingen API-nøkkel) | `uv tool install "syag[bedrock] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `azure` | Azure OpenAI Service (`--backend azure`, bruker `AZURE_OPENAI_API_KEY` + `AZURE_OPENAI_ENDPOINT`) | `uv tool install "syag[openai] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `sql` | Ekstraksjon av SQL-skjema | `uv tool install "syag[sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `postgres` | Live-introspeksjon av PostgreSQL (`--postgres DSN`) | `uv tool install "syag[postgres] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `dm` | BYOND DreamMaker `.dm`/`.dme` AST-ekstraksjon (kan trenge en C-kompilator + `python3-dev` hvis ingen wheel matcher plattformen din) | `uv tool install "syag[dm] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `terraform` | Terraform / HCL `.tf`/`.tfvars`/`.hcl` AST-ekstraksjon | `uv tool install "syag[terraform] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `pascal` | Pascal / Delphi `.pas`/`.dpr`/`.dpk`/`.inc` AST-ekstraksjon (mer nøyaktige `calls`/`inherits`-kanter; faller tilbake til en regex-ekstraktor når den mangler) | `uv tool install "syag[pascal] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `ocaml` | OCaml `.ml`/`.mli` AST-ekstraksjon | `uv tool install "syag[ocaml] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `commonlisp` | Common Lisp `.lisp`/`.cl`/`.lsp`/`.asd` AST-ekstraksjon | `uv tool install "syag[commonlisp] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `robot` | Robot Framework `.robot`/`.resource`-ekstraksjon (suiter, testtilfeller, nøkkelord, kanter for nøkkelordkall og ressurs-/biblioteksimport) | `uv tool install "syag[robot] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `chinese` | Kinesisk spørringssegmentering (jieba) | `uv tool install "syag[chinese] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `all` | Alt ovenfor | `uv tool install "syag[all] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |

</details>

---

## Få assistenten din til alltid å bruke grafen

Kjør dette én gang i prosjektet ditt etter at du har bygget en graf:

Kjør `syag <platform> install` én gang i prosjektet ditt, for eksempel `syag claude install` eller `syag codex install` (eller `syag install --platform <name>`).

Dette skriver en liten konfigurasjonsfil som forteller assistenten din at den skal konsultere kunnskapsgrafen for spørsmål om kodebasen, og foretrekke avgrensede spørringer som `syag query "<question>"` fremfor å lese hele rapporten eller greppe rå filer.

- **Hook-plattformer** (Claude Code, Gemini CLI): en hook utløses automatisk før søkelignende verktøykall (og, på Claude Code, før kildefiler leses én etter én via Read/Glob-verktøyene) og dytter assistenten din mot grafstien.
- **Instruksjonsfilplattformer** (Codex, OpenCode, Cursor osv.): vedvarende instruksjonsfiler (`AGENTS.md`, `.cursor/rules/` osv.) gir den samme spørring-først-veiledningen.

`GRAPH_REPORT.md` er fortsatt tilgjengelig for bred arkitekturgjennomgang.

Nøyaktig hvilke filer hver plattform skriver (CodeBuddys `CODEBUDDY.md` + `PreToolUse`-hooks, Codex' `AGENTS.md`, Kilos innebygde `.kilo`-plugin, Cursors `alwaysApply`-regel osv.) er dekket i **[Alltid-på-oppsett](../USER_GUIDE.md)**.

For å fjerne syag fra alle plattformer på én gang: `syag uninstall` (legg til `--purge` for også å slette `syag-out/`). Eller bruk kommandoen per plattform (f.eks. `syag claude uninstall`).

### CLI-ferdigheter eller MCP-instruksjoner?

Instruksjonene installert av `syag install` og de som følger med en Syag MCP-tilkobling, beskriver ulike måter å spørre en graf på:

| Oppsett | Veiledning å bruke | Spørringstilgang |
|---|---|---|
| Lokal CLI og installert assistentferdighet | Plattforminstruksjonene skrevet av `syag install` | Kjør `syag query`, `syag path` og `syag explain` mot den lokale grafen (`syag-out/` som standard). |
| Tilkoblet Syag MCP-server | Tilkoblingens instruksjoner og verktøyene som den serveren lister | Kall de listede MCP-verktøyene mot grafen som den tilkoblingen server. Verktøynavn og beskrivelser kommer fra serveren. |

Begge oppmuntrer til avgrensede grafspørringer før brede kildesøk. Velg instruksjonene som matcher verktøyene assistenten din faktisk har tilgang til; ingen av blokkene etablerer en universell presedensregel for assistentens instruksjonsfiler. Hvis du bruker begge integrasjonene, identifiser hvilken graf hver av dem spør, og velg én primær spørringssti i stedet for å kopiere to ubetingede instruksjonsblokker inn i `AGENTS.md`.

`syag install` installerer den lokale assistentintegrasjonen; den etablerer ikke en MCP-tilkobling. En MCP-klient trenger ikke å kjøre lokale CLI-spørringer for å bruke sin tilkoblede server. En lokalt vertsbasert server trenger fortsatt sin egen Syag-installasjon og graf, mens en vertsbasert tilkobling kan servere en graf som ikke er til stede i klientens arbeidskatalog. Hvis de forventede verktøyene mangler, sjekk den relevante CLI-installasjonen eller MCP-tilkoblingen i stedet for å behandle det andre oppsettets instruksjoner som utbyttbare.

---

## Koble til agenten din via MCP

Install the local MCP extra from the official source. Configure the client with the absolute path to the installed `syag-mcp` executable and `--graph /absolute/project/syag-out/graph.json`. No hosted account is required. For OpenCode 2.x, see the [release notes](https://github.com/TheHalfMoon/Syag/releases/tag/v0.1.0) and the local guide.

| Verktøy | Hva det gjør |
|---|---|
| `query_graph` | Still et spørsmål i klarspråk, og få tilbake den relevante delgrafen |
| `shortest_path` | Spor hvordan to noder henger sammen |
| `get_node` / `get_neighbors` | Slå opp en node og hva den berører |
| `get_community` / `god_nodes` | Detekterte klynger og de mest tilkoblede hubbene |
| `get_section` | Les en merket region av grafen |
| `graph_stats` | Grafens størrelse, språk og kantfordeling |

Serveren eksponerer også PR-verktøy (`list_prs`, `get_pr_impact`, `triage_prs`), slik at agenten din kan gjennomgå pull requests med grafkontekst.

---

## Hva som er i rapporten

`GRAPH_REPORT.md` oppsummerer de mest tilkoblede komponentene, delsystemene og nøkkelstiene for bred arkitekturgjennomgang. Hvordan grafen bygges og hva den inneholder: **[Slik fungerer syag](../USER_GUIDE.md)**.

---

## Hvilke filer den håndterer: ~40 språk

syag parser ~40 programmeringsspråk lokalt med tree-sitter AST, og kartlegger dokumenter, PDF-filer, bilder og lyd/video gjennom en valgfri semantisk gjennomgang. Full liste: **[Støttede input](../USER_GUIDE.md)**.

---

## Vanlige kommandoer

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

Se den [fullstendige kommandoreferansen](#full-command-reference) nedenfor.

---

## Ignorering av filer

syag respekterer `.gitignore` og støtter `--exclude`-mønstre og en prosjekt-`.syagignore`. Detaljer: **[Konfigurasjon](../USER_GUIDE.md)**.

## Prosjektkonfigurasjon

Opprett en `.syagrc` i skanneroten for innstillinger som hører til prosjektet snarere enn til én kjøring. Én `key=value` per linje; linjer som begynner med `#` er kommentarer.

**Tvetydige filendelser.** Noen filendelser betyr ulike språk i ulike prosjekter: `.inc` er PHP på pfSense, Pascal i et Delphi-tre, SQL eller assembly andre steder; `.h` er C eller C++; `.m` er Objective-C eller MATLAB. syag må velge én global standard, og når den velger feil, feiler ikke filen: den parses som feil språk og gir en håndfull tilfeldige noder, så grafen ser befolket ut mens de ekte symbolene mangler. Deklarer hva filendelsen betyr i repoet ditt:

```
# .syagrc
# A language name:
language.inc=php
# Or an extension syag already knows:
language.tpl=.ts
# Baked into the git hooks (see Team setup):
viz_node_limit=0
```

Deklarasjonen flyter gjennom klassifisering, valg av ekstraktor, grammatikk og resolusjon, imports, `syag watch` og AST-cachen (en fil som reparses under et annet språk, gjenbruker aldri den gamle oppføringen), og den samme `.syagrc` leses av `extract`, `update`, hookene, MCP-serveren og `/syag`-ferdigheten. En skrivefeil rapporteres én gang på stderr, og skanningen fortsetter med standardverdiene. Hvordan deklarasjoner samvirker med caching, inkrementelle ombygginger og importresolusjon: **[Konfigurasjon](../USER_GUIDE.md)**.

---

## Teamoppsett

Commit eller del grafen slik at hele teamet ditt spør mot den samme konteksten, og gjennomgå pull requests med grafkontekst. Se **[Del kontekst med teamet ditt](../USER_GUIDE.md)** og **[Gjennomgå pull requests](../USER_GUIDE.md)**.

---

## Bruke grafen direkte

Utover AI-assistenten din kan du spørre `graph.json` rett fra CLI-en med `syag query`, `syag path` og `syag explain`. Et navn som matcher flere noder, avvises med kandidatene listet opp i stedet for gjettet. Skript kan lese utfallet fra exit-koden: `0` et svar, `3` et tvetydig navn, `4` ingen matchende node. Se **[Still bedre grafspørsmål](../USER_GUIDE.md)** og **[spørringsreferansen](../USER_GUIDE.md)**.

---

## Miljøvariabler

Backends, API-nøkler, hook-atferd og justering styres av miljøvariabler. Full tabell: **[Konfigurasjon](../USER_GUIDE.md)**.

---

## Personvern

- **Kodefiler**: behandles lokalt via tree-sitter. Ingenting forlater maskinen din. Et korpus med kun kode krever ingen API-nøkkel: `syag extract` kjører helt offline. På et blandet repo, legg til `--code-only` for å indeksere bare koden og hoppe over dokumenter/PDF-filer/bilder som ellers ville trenge en LLM.
- **Video / lyd**: transkriberes lokalt med faster-whisper. Ingenting forlater maskinen din.
- **Dokumenter, PDF-filer, bilder**: sendes til AI-assistenten din for semantisk ekstraksjon (via `/syag`-ferdigheten, med modellen IDE-økten din kjører). Headless `syag extract` krever `GEMINI_API_KEY` / `GOOGLE_API_KEY` (Gemini), `MOONSHOT_API_KEY` (Kimi), `ANTHROPIC_API_KEY` (Claude), `OPENAI_API_KEY` (OpenAI), `DEEPSEEK_API_KEY` (DeepSeek), en kjørende Ollama-instans (`OLLAMA_BASE_URL`), AWS-legitimasjon via den standardmessige leverandørkjeden (Bedrock – ingen API-nøkkel nødvendig, bruker IAM), eller `claude`-CLI-binæren (Claude Code – ingen API-nøkkel nødvendig, bruker Claude-abonnementet ditt). Flagget `--dedup-llm` bruker samme nøkkel.
- **Datalagring**: `syag extract` oppdager automatisk hvilken leverandør som skal brukes basert på hvilken API-nøkkel som er satt (prioritet: Gemini → Kimi → Claude → OpenAI → DeepSeek → Azure → Bedrock → Ollama). For kode med krav til datalagring, bruk `--backend ollama` (helt lokal) eller angi et eksplisitt `--backend`-flagg. Kimi (`MOONSHOT_API_KEY`) rutes til Moonshot AI-servere i Kina.
- **Ingen telemetri**, ingen bruksporing, ingen analyse.
- **Spørringslogging**: hvert `syag query`-, `syag path`-, `syag explain`- og MCP `query_graph`-kall logges til `~/.cache/syag-queries.log` i JSON Lines-format (tidsstempel, spørsmål, korpus, returnerte noder, varighet). Fullstendige delgraf-svar lagres **ikke** som standard. Sett `SYAG_QUERY_LOG_DISABLE=1` for å melde deg av, eller `SYAG_QUERY_LOG=/dev/null` for å dempe uten å deaktivere kodestien.

---

## Feilsøking

Vanlige installasjons- og ekstraksjonsproblemer og løsningene deres: **[Feilsøking](../USER_GUIDE.md)**.

---

## Fullstendig kommandoreferanse

Hver kommando og hvert flagg, med eksempler: **[CLI-referanse](../USER_GUIDE.md)**.

---

## Reference additions

See [the full technical reference](../REFERENCE.md) for additional labeling limits, query configuration, the latest CLI options and examples. Hosted features are outside the local release. The original translated technical material is adapted from the licensed donor; native-language review is pending. The bare install command defaults to Claude Code; select your platform explicitly. Set SYAG_BACKEND=none for deterministic code-only use, because a backend can be auto-detected. Prefer the local guide for the current tested workflow.
