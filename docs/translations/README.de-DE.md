# Syag — Schnellstart

Syag verwandelt lokalen Quellcode und Dokumente in einen durchsuchbaren Wissensgraphen für Entwickler und Programmierassistenten.

## Installation

Installieren Sie Git und uv. Das Paket ist noch nicht auf PyPI veröffentlicht; verwenden Sie die offizielle Quelle.

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"
syag --help
~~~

## Lokale Analyse

Setzen Sie im Projektverzeichnis das Backend auf none. Die Codeanalyse benötigt dann weder ein Modell noch eine kostenpflichtige API.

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

## Suche und Integration

Ersetzen Sie die Funktionsnamen durch Namen aus Ihrem Projekt und wählen Sie nur die benötigte Integration. Prüfen Sie die Ergebnisse.

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## Weitere Informationen

Für Dokumente kann ein lokales Ollama eingerichtet werden. Die vollständige Anleitung behandelt MCP, Exporte, Aktualisierungen und Datenschutz. Website und gehosteter Dienst gehören noch nicht zu dieser Version.

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)

---

## Was es tut

Was Sie out of the box bekommen:

| Funktion | Was Sie erhalten |
|---|---|
| **Am stärksten verbundene Komponenten** | Die Konzepte, durch die alles fließt — die Hubs des Graphen (auch *god nodes* genannt) |
| **Subsysteme** | Der Graph, aufgeteilt in zusammenhängende Gruppen (Leiden *Communities*), jeweils mit einem LLM-freien Label |
| **Dateiübergreifende Verknüpfungen** | `calls` / `imports` / `inherits` / `mixes_in` aufgelöst über ~40 Sprachen via tree-sitter AST |
| **Query, path, explain** | Stellen Sie eine Frage, verfolgen Sie den Pfad zwischen zwei Dingen oder lassen Sie ein Konzept erklären, alles gegen `graph.json` |
| **Begründung + Dok-Referenzen** | `# NOTE:` / `# WHY:` Kommentare und ADR/RFC-Zitate werden zu erstklassigen Knoten, die mit dem Code verknüpft sind |
| **Über Code hinaus** | Dokumente, PDFs, Bilder und Video/Audio bilden sich alle in denselben Graphen ab |
| **Local-first** | Code wird lokal mit tree-sitter geparst (kein LLM, nichts verlässt Ihren Rechner); nur der semantische Durchlauf über Dokumente/Medien ruft ein Backend auf, und auch nur, wenn Sie eines konfigurieren |

---

## Wann Sie zu Syag greifen sollten

Greifen Sie zum Graphen, wenn Sie eine Codebasis verstehen müssen, nicht nur durchlesen wollen:

| Situation | Was Sie Syag fragen können |
|---|---|
| Einstieg in ein unbekanntes Projekt | „Erklären Sie, wie die wichtigsten Komponenten zusammenhängen." |
| Ändern einer gemeinsam genutzten Komponente | „Verfolgen Sie ihre Aufrufer und Abhängigkeiten." |
| Untersuchen eines Bugs | „Zeigen Sie den Pfad zwischen diesem Endpunkt und dem Speicher." |
| Rückkehr zu früherer Arbeit | „Finden Sie die relevanten Designentscheidungen und Notizen." |

---

## Voraussetzungen

| Anforderung | Minimum | Prüfen | Installieren |
|---|---|---|---|
| Python | 3.11.5–3.14 | `python --version` | [python.org](https://www.python.org/downloads/) |
| uv *(empfohlen)* | beliebig | `uv --version` | `curl -LsSf https://astral.sh/uv/install.sh \| sh` |
| pipx *(Alternative)* | beliebig | `pipx --version` | `pip install pipx` |

**macOS Schnellinstallation (Homebrew):**
```bash
brew install python@3.12 uv
```

**Windows Schnellinstallation:**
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

Führen Sie dann einmal `syag install` aus. Es erkennt, welchen Assistenten Sie nutzen, und registriert den Skill, sodass es keine Einrichtung pro Assistent gibt. Öffnen Sie Ihren KI-Assistenten und geben Sie `/syag .` ein.

Um den Assistenten-Skill in das aktuelle Repository statt in Ihr
Benutzerprofil zu installieren, fügen Sie `--project` hinzu:

```bash
syag install --project
syag install --project --platform codex
```

Projektbezogene Installationen schreiben unter das aktuelle Verzeichnis, zum Beispiel
`.claude/skills/syag/SKILL.md` oder `.agents/skills/syag/SKILL.md` (plus ein
`references/`-Sidecar, das der Skill bei Bedarf lädt), und
geben einen `git add`-Hinweis für Dateien aus, die committet werden können.
Per-Plattform-Befehle, die projektbezogene Installationen unterstützen, akzeptieren dasselbe Flag,
zum Beispiel `syag claude install --project` oder `syag codex install --project`.

> [!TIP]
> Stoßen Sie auf `command not found`, ein `pip`-Problem unter Mac/Windows, PowerShell-Quoting, `uvx`-Nutzung, Git-Hook-PATH-Eigenheiten oder den Strict-Modus? Siehe **[Installation](../USER_GUIDE.md)** und **[Fehlerbehebung](../USER_GUIDE.md)**.

<details>
<summary><b>Pick your platform</b> (20+ assistants, click to expand)</summary>

| Plattform | Installationsbefehl |
|----------|----------------|
| Claude Code (Linux/Mac) | `syag install` |
| Claude Code (Windows) | `syag install` (auto-detected) or `syag install --platform windows` |
| CodeBuddy | `syag install --platform codebuddy` |
| Codex | `syag install --platform codex` (mit `$syag` aufrufen) |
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

Codex-Nutzer benötigen außerdem `multi_agent = true` unter `[features]` in `~/.codex/config.toml` für parallele Extraktion. CodeBuddy verwendet denselben Agent-Tool- und PreToolUse-Hook-Mechanismus wie Claude Code. Factory Droid nutzt das `Task`-Tool für parallelen Subagent-Versand. OpenClaw und Aider nutzen sequenzielle Extraktion (die Unterstützung paralleler Agenten steckt auf diesen Plattformen noch in den Anfängen). Trae nutzt das Agent-Tool für parallelen Subagent-Versand und unterstützt **keine** `PreToolUse`-Hooks, daher ist AGENTS.md der stets aktive Mechanismus.

`--platform agents` (alias `--platform skills`) zielt auf die generischen framework-übergreifenden [Agent-Skills](https://github.com/anthropics/skills)-Verzeichnisse: den benutzer-globalen `~/.agents/skills/` der Spezifikation (gelesen von `npx skills` und spec-konformen Frameworks) für eine globale Installation, und `./.agents/skills/` für eine Projekt-Installation (`--project`). Das bloße `syag install` bleibt bewusst einplattformig (Claude Code): nutzen Sie die benannte `agents`-Plattform, wenn der Skill von jedem Framework auffindbar sein soll, das `.agents/skills` liest.

Pi hat keinen `PreToolUse`-Hook, daher registriert `syag pi guard install` eine native Pi-Erweiterung (über Pis eigenes `pi install <package directory>`), die das installierte `syag hook-guard` vor Pis `read`-, `grep`-, `find`- und suchartigen `bash`-Aufrufen ausführt. Entscheidungen über frische/veraltete Graphen und die `SYAG_HOOK_STRICT=1`-Verweigerung eines indizierten Lesevorgangs einmal pro Sitzung stammen aus derselben Richtlinie, sodass Pi dem Hook-Verhalten von Claude Code entspricht; die Anleitung kommt als `<system-reminder source="syag">`-Steuernachricht. Es benötigt Pi 0.58.4 oder neuer: frühere Versionen ließen eine Steuernachricht den Rest eines parallelen Tool-Call-Batches überspringen. Das Paket wird innerhalb der Syag-Installation ausgeliefert, installieren Sie Syag also persistent (`uv tool install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` oder `pipx install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"`, nicht `uvx`), starten Sie Pi nach Installation oder Upgrade neu und entfernen Sie es mit `syag pi guard uninstall`. Nur lokale Dateiziele werden inspiziert; der Hook benötigt `syag` auf einem absoluten `PATH`-Eintrag außerhalb des Projekts, ist auf einen Aufruf von zwei Sekunden, 256 KiB-rein/64 KiB-raus begrenzt und schlägt fail-open. Dasselbe Paket lädt auch in [Oh My Pi](https://github.com/can1357/oh-my-pi): `omp plugin install "$(syag pi guard path)"`. Der registrierte Pfad enthält die Python-Version und das venv, führen Sie `syag pi guard install` also nach einer Änderung an einem von beiden erneut aus, und entfernen Sie den alten Eintrag mit `pi remove <old path>`.

> Codex verwendet `$syag` statt `/syag`.

</details>

<details>
<summary><b>Optional extras</b> (install only what you need)</summary>

| Extra | Was es hinzufügt | Installieren |
|---|---|---|
| `pdf` | PDF-Extraktion | `uv tool install "syag[pdf] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `office` | `.docx`- und `.xlsx`-Unterstützung | `uv tool install "syag[office] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `google` | Google Sheets Rendering | `uv tool install "syag[google] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `video` | Video/Audio-Transkription (faster-whisper + yt-dlp) | `uv tool install "syag[video] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `mcp` | MCP stdio-Server | `uv tool install "syag[mcp] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `neo4j` | Neo4j Push-Unterstützung | `uv tool install "syag[neo4j] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `falkordb` | FalkorDB Push-Unterstützung | `uv tool install "syag[falkordb] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `svg` | SVG-Graphexport | `uv tool install "syag[svg] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `leiden` | Leiden-Community-Erkennung (graspologic auf Python < 3.13; natives Backend auf 3.13+) | `uv tool install "syag[leiden] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `ollama` | Ollama lokale Inferenz | `uv tool install "syag[ollama] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `openai` | OpenAI / OpenAI-kompatible APIs | `uv tool install "syag[openai] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `gemini` | Google Gemini API | `uv tool install "syag[gemini] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `anthropic` | Anthropic Claude API (`--backend claude`, uses `ANTHROPIC_API_KEY`) | `uv tool install "syag[anthropic] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `bedrock` | AWS Bedrock (uses IAM, no API key) | `uv tool install "syag[bedrock] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `azure` | Azure OpenAI Service (`--backend azure`, uses `AZURE_OPENAI_API_KEY` + `AZURE_OPENAI_ENDPOINT`) | `uv tool install "syag[openai] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `sql` | SQL-Schema-Extraktion | `uv tool install "syag[sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `postgres` | Live-PostgreSQL-Introspektion (`--postgres DSN`) | `uv tool install "syag[postgres] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `dm` | BYOND DreamMaker `.dm`/`.dme` AST-Extraktion (benötigt möglicherweise einen C-Compiler + `python3-dev`, falls kein Wheel zu Ihrer Plattform passt) | `uv tool install "syag[dm] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `terraform` | Terraform / HCL `.tf`/`.tfvars`/`.hcl` AST-Extraktion | `uv tool install "syag[terraform] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `pascal` | Pascal / Delphi `.pas`/`.dpr`/`.dpk`/`.inc` AST-Extraktion (genauere `calls`/`inherits`-Kanten; fällt auf einen Regex-Extraktor zurück, wenn nicht vorhanden) | `uv tool install "syag[pascal] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `ocaml` | OCaml `.ml`/`.mli` AST-Extraktion | `uv tool install "syag[ocaml] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `commonlisp` | Common Lisp `.lisp`/`.cl`/`.lsp`/`.asd` AST-Extraktion | `uv tool install "syag[commonlisp] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `robot` | Robot Framework `.robot`/`.resource`-Extraktion (Suites, Testfälle, Keywords, Keyword-Call- und Resource/Library-Import-Kanten) | `uv tool install "syag[robot] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `chinese` | Chinesische Query-Segmentierung (jieba) | `uv tool install "syag[chinese] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `all` | Alles oben Genannte | `uv tool install "syag[all] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |

</details>

---

## Bringen Sie Ihren Assistenten dazu, den Graphen immer zu nutzen

Führen Sie dies einmal in Ihrem Projekt aus, nachdem Sie einen Graphen erstellt haben:

Führen Sie `syag <platform> install` einmal in Ihrem Projekt aus, zum Beispiel `syag claude install` oder `syag codex install` (oder `syag install --platform <name>`).

Dies schreibt eine kleine Konfigurationsdatei, die Ihrem Assistenten sagt, den Wissensgraphen für Codebasis-Fragen zu konsultieren und begrenzte Abfragen wie `syag query "<question>"` dem Lesen des vollständigen Berichts oder dem Grep roher Dateien vorzuziehen.

- **Hook-Plattformen** (Claude Code, Gemini CLI): ein Hook feuert automatisch vor suchartigen Tool-Aufrufen (und, bei Claude Code, bevor Quelldateien einzeln über die Read/Glob-Tools gelesen werden) und lenkt Ihren Assistenten in Richtung des Graphenpfads.
- **Instruktionsdatei-Plattformen** (Codex, OpenCode, Cursor usw.): persistente Instruktionsdateien (`AGENTS.md`, `.cursor/rules/` usw.) liefern dieselbe query-first-Anleitung.

`GRAPH_REPORT.md` steht weiterhin für eine breite Architekturüberprüfung zur Verfügung.

Welche Dateien jede Plattform genau schreibt (CodeBuddys `CODEBUDDY.md` + `PreToolUse`-Hooks, Codex' `AGENTS.md`, Kilos natives `.kilo`-Plugin, Cursors `alwaysApply`-Regel usw.) wird in **[Always-on-Einrichtung](../USER_GUIDE.md)** behandelt.

Um syag von allen Plattformen auf einmal zu entfernen: `syag uninstall` (fügen Sie `--purge` hinzu, um auch `syag-out/` zu löschen). Oder nutzen Sie den Per-Plattform-Befehl (z. B. `syag claude uninstall`).

### CLI-Skills oder MCP-Instruktionen?

Die von `syag install` installierten Instruktionen und jene, die mit einer Syag-MCP-Verbindung geliefert werden, beschreiben unterschiedliche Wege, einen Graphen abzufragen:

| Einrichtung | Zu nutzende Anleitung | Abfragezugriff |
|---|---|---|
| Lokale CLI und installierter Assistenten-Skill | Die von `syag install` geschriebenen Plattform-Instruktionen | Führen Sie `syag query`, `syag path` und `syag explain` gegen den lokalen Graphen aus (`syag-out/` standardmäßig). |
| Verbundener Syag-MCP-Server | Die Instruktionen der Verbindung und die von diesem Server aufgelisteten Tools | Rufen Sie die aufgelisteten MCP-Tools gegen den von dieser Verbindung bereitgestellten Graphen auf. Tool-Namen und -Beschreibungen stammen vom Server. |

Beide empfehlen begrenzte Graphenabfragen vor breiten Quellensuchen. Wählen Sie die Instruktionen, die zu den Tools passen, auf die Ihr Assistent tatsächlich zugreifen kann; keiner der Blöcke legt eine universelle Vorrangregel für die Instruktionsdateien Ihres Assistenten fest. Wenn Sie beide Integrationen nutzen, identifizieren Sie, welchen Graphen jede abfragt, und wählen Sie einen primären Abfragepfad, statt zwei unbedingte Instruktionsblöcke in `AGENTS.md` zu kopieren.

`syag install` installiert die lokale Assistenten-Integration; es stellt keine MCP-Verbindung her. Ein MCP-Client muss keine lokalen CLI-Abfragen ausführen, um seinen verbundenen Server zu nutzen. Ein lokal gehosteter Server benötigt weiterhin seine eigene Syag-Installation und einen Graphen, während eine gehostete Verbindung einen Graphen bereitstellen kann, der nicht im Arbeitsverzeichnis des Clients vorhanden ist. Wenn die erwarteten Tools fehlen, prüfen Sie die relevante CLI-Installation oder MCP-Verbindung, statt die Instruktionen der jeweils anderen Einrichtung als austauschbar zu behandeln.

---

## Verbinden Sie Ihren Assistenten über MCP

Install the local MCP extra from the official source. Configure the client with the absolute path to the installed `syag-mcp` executable and `--graph /absolute/project/syag-out/graph.json`. No hosted account is required. For OpenCode 2.x, see the [release notes](https://github.com/TheHalfMoon/Syag/releases/tag/v0.1.0) and the local guide.

| Tool | Was es tut |
|---|---|
| `query_graph` | Stellen Sie eine Frage in natürlicher Sprache und erhalten Sie den relevanten Teilgraphen zurück |
| `shortest_path` | Verfolgen, wie zwei Nodes verbunden sind |
| `get_node` / `get_neighbors` | Einen Node nachschlagen und womit er in Berührung kommt |
| `get_community` / `god_nodes` | Erkannte Communities und die am stärksten vernetzten Hubs |
| `get_section` | Eine beschriftete Region des Graphen lesen |
| `graph_stats` | Größe, Sprachen und Kantenaufschlüsselung des Graphen |

Der Server stellt außerdem PR-Tools bereit (`list_prs`, `get_pr_impact`, `triage_prs`), sodass Ihr Assistent Pull Requests mit Graphkontext überprüfen kann.

---

## Was im Bericht steht

`GRAPH_REPORT.md` fasst die am stärksten verbundenen Komponenten, Subsysteme und Schlüsselpfade für eine breite Architekturüberprüfung zusammen. Wie der Graph erstellt wird und was er enthält: **[Wie syag funktioniert](../USER_GUIDE.md)**.

---

## Welche Dateien es verarbeitet: ~40 languages

syag parst ~40 Programmiersprachen lokal mit tree-sitter AST und bildet Dokumente, PDFs, Bilder und Audio/Video über einen optionalen semantischen Durchlauf ab. Vollständige Liste: **[Unterstützte Eingaben](../USER_GUIDE.md)**.

---

## Gängige Befehle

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

Siehe die [vollständige Befehlsreferenz](#full-command-reference) unten.

---

## Dateien ignorieren

syag beachtet `.gitignore` und unterstützt `--exclude`-Muster sowie ein projektbezogenes `.syagignore`. Details: **[Konfiguration](../USER_GUIDE.md)**.

## Projektkonfiguration

Erstellen Sie eine `.syagrc` im Scan-Root für Einstellungen, die zum Projekt gehören statt zu einem einzelnen Lauf. Ein `key=value` pro Zeile; Zeilen, die mit `#` beginnen, sind Kommentare.

**Mehrdeutige Erweiterungen.** Manche Erweiterungen bedeuten in verschiedenen Projekten verschiedene Sprachen: `.inc` ist PHP in pfSense, Pascal in einem Delphi-Baum, SQL oder Assembler anderswo; `.h` ist C oder C++; `.m` ist Objective-C oder MATLAB. syag muss einen globalen Standard wählen, und wenn es falsch wählt, schlägt die Datei nicht fehl: sie wird als falsche Sprache geparst und liefert eine Handvoll beiläufiger Knoten, sodass der Graph bevölkert aussieht, während die echten Symbole fehlen. Deklarieren Sie, was die Erweiterung in Ihrem Repo bedeutet:

```
# .syagrc
# A language name:
language.inc=php
# Or an extension syag already knows:
language.tpl=.ts
# Baked into the git hooks (see Team setup):
viz_node_limit=0
```

Die Deklaration fließt durch Klassifizierung, Extraktor-Auswahl, Grammatik und Auflösung, Imports, `syag watch` und den AST-Cache (eine unter einer anderen Sprache neu geparste Datei nutzt nie den alten Eintrag wieder), und dieselbe `.syagrc` wird von `extract`, `update`, den Hooks, dem MCP-Server und dem `/syag`-Skill gelesen. Ein Tippfehler wird einmal auf stderr gemeldet, und der Scan läuft mit den Standardwerten weiter. Wie Deklarationen mit Caching, inkrementellen Neuerstellungen und Import-Auflösung zusammenwirken: **[Konfiguration](../USER_GUIDE.md)**.

---

## Team-Einrichtung

Committen oder teilen Sie den Graphen, damit Ihr ganzes Team denselben Kontext abfragt, und überprüfen Sie Pull Requests mit Graphenkontext. Siehe **[Kontext mit Ihrem Team teilen](../USER_GUIDE.md)** und **[Pull Requests überprüfen](../USER_GUIDE.md)**.

---

## Den Graphen direkt nutzen

Über Ihren KI-Assistenten hinaus können Sie `graph.json` direkt von der CLI aus mit `syag query`, `syag path` und `syag explain` abfragen. Ein Name, der auf mehrere Knoten passt, wird mit aufgelisteten Kandidaten abgelehnt, statt geraten. Skripte können das Ergebnis aus dem Exit-Code lesen: `0` eine Antwort, `3` ein mehrdeutiger Name, `4` kein passender Knoten. Siehe **[Bessere Graphenfragen stellen](../USER_GUIDE.md)** und die **[Query-Referenz](../USER_GUIDE.md)**.

---

## Umgebungsvariablen

Backends, API-Schlüssel, Hook-Verhalten und Feinabstimmung werden durch Umgebungsvariablen gesteuert. Vollständige Tabelle: **[Konfiguration](../USER_GUIDE.md)**.

---

## Datenschutz

- **Code-Dateien**: lokal via tree-sitter verarbeitet. Nichts verlässt Ihren Rechner. Ein reiner Code-Korpus benötigt keinen API-Schlüssel: `syag extract` läuft vollständig offline. Fügen Sie bei einem gemischten Repo `--code-only` hinzu, um nur den Code zu indizieren und die Dokumente/PDFs/Bilder zu überspringen, die sonst ein LLM benötigen würden.
- **Video / Audio**: lokal mit faster-whisper transkribiert. Nichts verlässt Ihren Rechner.
- **Dokumente, PDFs, Bilder**: zur semantischen Extraktion an Ihren KI-Assistenten gesendet (über den `/syag`-Skill, unter Nutzung des Modells, das Ihre IDE-Sitzung ausführt). Headless `syag extract` benötigt `GEMINI_API_KEY` / `GOOGLE_API_KEY` (Gemini), `MOONSHOT_API_KEY` (Kimi), `ANTHROPIC_API_KEY` (Claude), `OPENAI_API_KEY` (OpenAI), `DEEPSEEK_API_KEY` (DeepSeek), eine laufende Ollama-Instanz (`OLLAMA_BASE_URL`), AWS-Anmeldedaten über die Standard-Provider-Kette (Bedrock - kein API-Schlüssel nötig, nutzt IAM) oder das `claude`-CLI-Binary (Claude Code - kein API-Schlüssel nötig, nutzt Ihr Claude-Abonnement). Das `--dedup-llm`-Flag nutzt denselben Schlüssel.
- **Datenresidenz**: `syag extract` erkennt automatisch, welchen Provider es nutzt, basierend darauf, welcher API-Schlüssel gesetzt ist (Priorität: Gemini → Kimi → Claude → OpenAI → DeepSeek → Azure → Bedrock → Ollama). Für Code mit Datenresidenz-Anforderungen nutzen Sie `--backend ollama` (vollständig lokal) oder übergeben Sie ein explizites `--backend`-Flag. Kimi (`MOONSHOT_API_KEY`) leitet zu Moonshot-AI-Servern in China.
- **Keine Telemetrie**, kein Nutzungs-Tracking, keine Analytik.
- **Query-Logging**: jeder `syag query`-, `syag path`-, `syag explain`- und MCP-`query_graph`-Aufruf wird im JSON-Lines-Format in `~/.cache/syag-queries.log` geloggt (Zeitstempel, Frage, Korpus, zurückgegebene Knoten, Dauer). Vollständige Teilgraph-Antworten werden standardmäßig **nicht** gespeichert. Setzen Sie `SYAG_QUERY_LOG_DISABLE=1`, um sich abzumelden, oder `SYAG_QUERY_LOG=/dev/null`, um ohne Deaktivierung des Codepfads stumm zu schalten.

---

## Fehlerbehebung

Häufige Installations- und Extraktionsprobleme und ihre Lösungen: **[Fehlerbehebung](../USER_GUIDE.md)**.

---

## Vollständige Befehlsreferenz

Jeder Befehl und jedes Flag, mit Beispielen: **[CLI-Referenz](../USER_GUIDE.md)**.

---

## Reference additions

See [the full technical reference](../REFERENCE.md) for additional labeling limits, query configuration, the latest CLI options and examples. Hosted features are outside the local release. The original translated technical material is adapted from the licensed donor; native-language review is pending. The bare install command defaults to Claude Code; select your platform explicitly. Set SYAG_BACKEND=none for deterministic code-only use, because a backend can be auto-detected. Prefer the local guide for the current tested workflow.
