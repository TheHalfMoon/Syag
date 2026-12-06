# Syag — Pornire rapidă

Syag transformă codul sursă și documentele locale într-un graf de cunoștințe interogabil pentru dezvoltatori și asistenți de programare.

## Instalare

Instalați Git și uv. Pachetul nu este încă publicat pe PyPI; utilizați sursa oficială.

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"
syag --help
~~~

## Analiză locală

În directorul proiectului, setați backend la none. Analiza codului nu necesită model sau API cu plată.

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

## Căutare și integrare

Înlocuiți numele funcțiilor cu cele din proiect și alegeți doar integrarea necesară. Verificați rezultatele.

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## Mai multe informații

Pentru documente se poate configura Ollama local. Ghidul complet descrie MCP, exporturile, actualizările și confidențialitatea. Site-ul și serviciul găzduit nu sunt încă incluse.

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)

---

## Ce face

Ce obțineți direct din cutie:

| Capabilitate | Ce obțineți |
|---|---|
| **Cele mai conectate componente** | Conceptele prin care curge totul — huburile grafului (numite și *god nodes*) |
| **Subsisteme** | Graful împărțit în grupuri coezive (Leiden *communities*), fiecare cu o etichetă fără LLM |
| **Legături între fișiere** | `calls` / `imports` / `inherits` / `mixes_in` rezolvate în ~40 de limbaje prin tree-sitter AST |
| **Interogare, cale, explicație** | Puneți o întrebare, trasați calea dintre două lucruri sau explicați un concept, totul pe baza `graph.json` |
| **Justificare + referințe doc** | Comentariile `# NOTE:` / `# WHY:` și citările ADR/RFC devin noduri de prim rang legate de cod |
| **Dincolo de cod** | Documentația, PDF-urile, imaginile și videoclipurile/audio se mapează toate în același graf |
| **Local în primul rând** | Codul este analizat local cu tree-sitter (fără LLM, nimic nu părăsește mașina voastră); doar trecerea semantică peste documente/media apelează un backend, și doar dacă configurați unul |

---

## Când să apelați la Syag

Apelați la graf când aveți nevoie să înțelegeți o bază de cod, nu doar să o parcurgeți:

| Situație | Ce să întrebați Syag |
|---|---|
| Alăturarea unui proiect necunoscut | „Explicați cum se conectează componentele principale.” |
| Modificarea unei componente partajate | „Trasați apelanții și dependențele sale.” |
| Investigarea unui bug | „Arătați calea dintre acest endpoint și stocare.” |
| Revenirea la o lucrare anterioară | „Găsiți deciziile de proiectare și notițele relevante.” |

---

## Cerințe prealabile

| Cerință | Minim | Verificare | Instalare |
|---|---|---|---|
| Python | 3.11.5–3.14 | `python --version` | [python.org](https://www.python.org/downloads/) |
| uv *(recomandat)* | oricare | `uv --version` | `curl -LsSf https://astral.sh/uv/install.sh \| sh` |
| pipx *(alternativă)* | oricare | `pipx --version` | `pip install pipx` |

**Instalare rapidă pe macOS (Homebrew):**
```bash
brew install python@3.12 uv
```

**Instalare rapidă pe Windows:**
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

Apoi rulați `syag install` o dată. Detectează ce asistent rulați și înregistrează skill-ul, așa că nu există configurare per asistent. Deschideți asistentul AI și tastați `/syag .`

Pentru a instala skill-ul asistentului în depozitul curent în loc de profilul
vostru de utilizator, adăugați `--project`:

```bash
syag install --project
syag install --project --platform codex
```

Instalările la nivel de proiect scriu în directorul curent, de exemplu
`.claude/skills/syag/SKILL.md` sau `.agents/skills/syag/SKILL.md` (plus un
sidecar `references/` pe care skill-ul îl încarcă la cerere), și
afișează un indiciu `git add` pentru fișierele care pot fi comise.
Comenzile per platformă care acceptă instalări la nivel de proiect acceptă aceeași opțiune,
de exemplu `syag claude install --project` sau `syag codex install --project`.

> [!TIP]
> Întâmpinați `command not found`, o problemă `pip`-pe-Mac/Windows, citarea PowerShell, utilizarea `uvx`, ciudățenii PATH la git-hook sau modul strict? Vedeți **[Instalare](../USER_GUIDE.md)** și **[Depanare](../USER_GUIDE.md)**.

<details>
<summary><b>Alegeți-vă platforma</b> (20+ asistenți, faceți clic pentru a extinde)</summary>

| Platformă | Comandă de instalare |
|----------|----------------|
| Claude Code (Linux/Mac) | `syag install` |
| Claude Code (Windows) | `syag install` (detectat automat) sau `syag install --platform windows` |
| CodeBuddy | `syag install --platform codebuddy` |
| Codex | `syag install --platform codex` (se invocă cu `$syag`) |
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
| Agent Skills (între framework-uri) | `syag install --platform agents` (alias `--platform skills`) |
| Kiro IDE/CLI | `syag kiro install` |
| Pi coding agent | `syag install --platform pi`, plus `syag pi guard install` pentru guard-ul nativ |
| Cursor | `syag cursor install` |
| Devin CLI | `syag devin install` |
| Google Antigravity | `syag antigravity install` |

Utilizatorii Codex au nevoie și de `multi_agent = true` sub `[features]` în `~/.codex/config.toml` pentru extracția paralelă. CodeBuddy folosește același mecanism de unealtă Agent și hook PreToolUse ca și Claude Code. Factory Droid folosește unealta `Task` pentru dispecerizarea paralelă a subagenților. OpenClaw și Aider folosesc extracție secvențială (suportul pentru agenți paraleli este încă la început pe aceste platforme). Trae folosește unealta Agent pentru dispecerizarea paralelă a subagenților și **nu** acceptă hook-uri `PreToolUse`, așa că AGENTS.md este mecanismul mereu activ.

`--platform agents` (alias `--platform skills`) vizează locațiile generice, între framework-uri, [Agent-Skills](https://github.com/anthropics/skills): `~/.agents/skills/` la nivel de utilizator din specificație (citit de `npx skills` și de framework-urile conforme cu specificația) pentru o instalare globală, și `./.agents/skills/` pentru o instalare la nivel de proiect (`--project`). Simplul `syag install` rămâne, prin design, pe o singură platformă (Claude Code): folosiți platforma numită `agents` când vreți ca skill-ul să fie descoperit de orice framework care citește `.agents/skills`.

Pi nu are hook `PreToolUse`, așa că `syag pi guard install` înregistrează o extensie Pi nativă (prin propriul `pi install <package directory>` al Pi) care rulează `syag hook-guard` instalat înaintea apelurilor `read`, `grep`, `find` și a celor de tip căutare `bash` ale Pi. Deciziile de graf proaspăt/învechit și refuzul de citire indexată o dată pe sesiune cu `SYAG_HOOK_STRICT=1` provin din aceeași politică, așa că Pi se potrivește cu comportamentul hook-urilor din Claude Code; îndrumarea sosește ca un mesaj de ghidare `<system-reminder source="syag">`. Necesită Pi 0.58.4 sau mai nou: versiunile anterioare lăsau un mesaj de ghidare să sară peste restul unui lot paralel de apeluri de unelte. Pachetul este livrat în interiorul instalării Syag, așa că instalați Syag persistent (`uv tool install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` sau `pipx install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"`, nu `uvx`), reporniți Pi după instalare sau actualizare și eliminați-l cu `syag pi guard uninstall`. Sunt inspectate doar țintele de fișiere locale; hook-ul are nevoie de `syag` pe o intrare `PATH` absolută din afara proiectului, este limitat la un apel de două secunde, 256 KiB-intrare/64 KiB-ieșire, și eșuează deschis. Același pachet se încarcă și în [Oh My Pi](https://github.com/can1357/oh-my-pi): `omp plugin install "$(syag pi guard path)"`. Calea înregistrată conține versiunea Python și venv-ul, așa că rerulați `syag pi guard install` după schimbarea oricăreia și eliminați intrarea veche cu `pi remove <old path>`.

> Codex folosește `$syag` în loc de `/syag`.

</details>

<details>
<summary><b>Extra opționale</b> (instalați doar ce vă trebuie)</summary>

| Extra | Ce adaugă | Instalare |
|---|---|---|
| `pdf` | Extracție PDF | `uv tool install "syag[pdf] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `office` | Suport `.docx` și `.xlsx` | `uv tool install "syag[office] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `google` | Randare Google Sheets | `uv tool install "syag[google] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `video` | Transcriere video/audio (faster-whisper + yt-dlp) | `uv tool install "syag[video] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `mcp` | Server MCP stdio | `uv tool install "syag[mcp] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `neo4j` | Suport push Neo4j | `uv tool install "syag[neo4j] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `falkordb` | Suport push FalkorDB | `uv tool install "syag[falkordb] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `svg` | Export graf SVG | `uv tool install "syag[svg] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `leiden` | Detecție comunități Leiden (graspologic pe Python < 3.13; backend nativ pe 3.13+) | `uv tool install "syag[leiden] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `ollama` | Inferență locală Ollama | `uv tool install "syag[ollama] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `openai` | API-uri OpenAI / compatibile OpenAI | `uv tool install "syag[openai] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `gemini` | API Google Gemini | `uv tool install "syag[gemini] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `anthropic` | API Anthropic Claude (`--backend claude`, folosește `ANTHROPIC_API_KEY`) | `uv tool install "syag[anthropic] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `bedrock` | AWS Bedrock (folosește IAM, fără cheie API) | `uv tool install "syag[bedrock] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `azure` | Azure OpenAI Service (`--backend azure`, folosește `AZURE_OPENAI_API_KEY` + `AZURE_OPENAI_ENDPOINT`) | `uv tool install "syag[openai] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `sql` | Extracție schemă SQL | `uv tool install "syag[sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `postgres` | Introspecție PostgreSQL live (`--postgres DSN`) | `uv tool install "syag[postgres] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `dm` | Extracție AST BYOND DreamMaker `.dm`/`.dme` (poate necesita un compilator C + `python3-dev` dacă niciun wheel nu se potrivește platformei voastre) | `uv tool install "syag[dm] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `terraform` | Extracție AST Terraform / HCL `.tf`/`.tfvars`/`.hcl` | `uv tool install "syag[terraform] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `pascal` | Extracție AST Pascal / Delphi `.pas`/`.dpr`/`.dpk`/`.inc` (muchii `calls`/`inherits` mai precise; revine la un extractor regex când lipsește) | `uv tool install "syag[pascal] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `ocaml` | Extracție AST OCaml `.ml`/`.mli` | `uv tool install "syag[ocaml] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `commonlisp` | Extracție AST Common Lisp `.lisp`/`.cl`/`.lsp`/`.asd` | `uv tool install "syag[commonlisp] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `robot` | Extracție Robot Framework `.robot`/`.resource` (suite-uri, cazuri de test, cuvinte-cheie, muchii de apel de cuvânt-cheie și de import resursă/bibliotecă) | `uv tool install "syag[robot] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `chinese` | Segmentare interogări în chineză (jieba) | `uv tool install "syag[chinese] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `all` | Tot ce e mai sus | `uv tool install "syag[all] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |

</details>

---

## Faceți asistentul să folosească mereu graful

Rulați asta o dată în proiectul vostru după construirea unui graf:

Rulați `syag <platform> install` o dată în proiectul vostru, de exemplu `syag claude install` sau `syag codex install` (sau `syag install --platform <name>`).

Asta scrie un mic fișier de configurare care îi spune asistentului vostru să consulte graful de cunoștințe pentru întrebări despre baza de cod, preferând interogări delimitate precum `syag query "<question>"` în locul citirii raportului complet sau al grep-ului prin fișiere brute.

- **Platforme cu hook-uri** (Claude Code, Gemini CLI): un hook se declanșează automat înaintea apelurilor de unelte de tip căutare (și, pe Claude Code, înainte de citirea fișierelor sursă unul câte unul prin uneltele Read/Glob) și împinge asistentul către calea grafului.
- **Platforme cu fișiere de instrucțiuni** (Codex, OpenCode, Cursor etc.): fișierele de instrucțiuni persistente (`AGENTS.md`, `.cursor/rules/` etc.) oferă aceeași îndrumare „întâi interogarea”.

`GRAPH_REPORT.md` este în continuare disponibil pentru revizuirea amplă a arhitecturii.

Exact ce fișiere scrie fiecare platformă (`CODEBUDDY.md` + hook-uri `PreToolUse` pentru CodeBuddy, `AGENTS.md` pentru Codex, pluginul nativ `.kilo` pentru Kilo, regula `alwaysApply` pentru Cursor și așa mai departe) este acoperit în **[Configurare mereu activă](../USER_GUIDE.md)**.

Pentru a elimina syag de pe toate platformele deodată: `syag uninstall` (adăugați `--purge` pentru a șterge și `syag-out/`). Sau folosiți comanda per platformă (de ex. `syag claude uninstall`).

### Skill-uri CLI sau instrucțiuni MCP?

Instrucțiunile instalate de `syag install` și cele furnizate cu o conexiune Syag MCP descriu moduri diferite de a interoga un graf:

| Configurare | Îndrumare de folosit | Acces la interogare |
|---|---|---|
| CLI local și skill de asistent instalat | Instrucțiunile de platformă scrise de `syag install` | Rulați `syag query`, `syag path` și `syag explain` pe graful local (`syag-out/` în mod implicit). |
| Server Syag MCP conectat | Instrucțiunile conexiunii și uneltele listate de acel server | Apelați uneltele MCP listate pe graful servit de acea conexiune. Numele și descrierile uneltelor provin de la server. |

Ambele încurajează interogări delimitate ale grafului înaintea căutărilor ample în sursă. Alegeți instrucțiunile care se potrivesc cu uneltele la care asistentul vostru are efectiv acces; niciunul dintre blocuri nu stabilește o regulă universală de precedență pentru fișierele de instrucțiuni ale asistentului vostru. Dacă folosiți ambele integrări, identificați ce graf interoghează fiecare și alegeți o cale principală de interogare în loc să copiați două blocuri de instrucțiuni necondiționate în `AGENTS.md`.

`syag install` instalează integrarea locală a asistentului; nu stabilește o conexiune MCP. Un client MCP nu are nevoie să ruleze interogări CLI locale pentru a-și folosi serverul conectat. Un server găzduit local are totuși nevoie de propria instalare Syag și de propriul graf, în timp ce o conexiune găzduită poate servi un graf care nu este prezent în directorul de lucru al clientului. Dacă uneltele așteptate lipsesc, verificați instalarea CLI relevantă sau conexiunea MCP în loc să tratați instrucțiunile celeilalte configurări ca interschimbabile.

---

## Conectați-vă agentul prin MCP

Install the local MCP extra from the official source. Configure the client with the absolute path to the installed `syag-mcp` executable and `--graph /absolute/project/syag-out/graph.json`. No hosted account is required. For OpenCode 2.x, see the [release notes](https://github.com/TheHalfMoon/Syag/releases/tag/v0.1.0) and the local guide.

| Unealtă | Ce face |
|---|---|
| `query_graph` | Puneți o întrebare în limbaj natural și primiți subgraful relevant |
| `shortest_path` | Trasați cum se conectează două noduri |
| `get_node` / `get_neighbors` | Căutați un nod și cu ce este în contact |
| `get_community` / `god_nodes` | Clusterele detectate și hub-urile cele mai conectate |
| `get_section` | Citiți o regiune etichetată a grafului |
| `graph_stats` | Dimensiunea, limbajele și defalcarea muchiilor grafului |

Serverul expune și unelte pentru PR (`list_prs`, `get_pr_impact`, `triage_prs`), astfel încât agentul vostru să poată revizui pull request-uri cu context de graf.

---

## Ce este în raport

`GRAPH_REPORT.md` rezumă cele mai conectate componente, subsistemele și căile-cheie pentru revizuirea amplă a arhitecturii. Cum este construit graful și ce conține: **[Cum funcționează syag](../USER_GUIDE.md)**.

---

## Ce fișiere gestionează: ~40 de limbaje

syag analizează ~40 de limbaje de programare local cu tree-sitter AST și mapează documentația, PDF-urile, imaginile și audio/video printr-o trecere semantică opțională. Lista completă: **[Intrări acceptate](../USER_GUIDE.md)**.

---

## Comenzi uzuale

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

Vedeți [referința completă a comenzilor](#full-command-reference) mai jos.

---

## Ignorarea fișierelor

syag respectă `.gitignore` și acceptă tipare `--exclude` și un `.syagignore` la nivel de proiect. Detalii: **[Configurare](../USER_GUIDE.md)**.

## Configurarea proiectului

Creați un `.syagrc` în rădăcina de scanare pentru setări care aparțin proiectului, nu unei singure rulări. Câte un `key=value` pe linie; liniile care încep cu `#` sunt comentarii.

**Extensii ambigue.** Unele extensii înseamnă limbaje diferite în proiecte diferite: `.inc` este PHP pe pfSense, Pascal într-un arbore Delphi, SQL sau assembly în altă parte; `.h` este C sau C++; `.m` este Objective-C sau MATLAB. syag trebuie să aleagă o singură valoare implicită globală, iar când alege greșit fișierul nu eșuează: se analizează ca limbajul greșit și produce o mână de noduri incidentale, așa că graful pare populat în timp ce simbolurile reale lipsesc. Declarați ce înseamnă extensia în repo-ul vostru:

```
# .syagrc
# A language name:
language.inc=php
# Or an extension syag already knows:
language.tpl=.ts
# Baked into the git hooks (see Team setup):
viz_node_limit=0
```

Declarația curge prin clasificare, selecția extractorului, gramatică și rezolvare, importuri, `syag watch` și cache-ul AST (un fișier re-analizat sub un limbaj diferit nu reutilizează niciodată intrarea veche), iar același `.syagrc` este citit de `extract`, `update`, hook-uri, serverul MCP și skill-ul `/syag`. O greșeală de tastare este raportată o dată pe stderr, iar scanarea continuă cu valorile implicite. Cum interacționează declarațiile cu cache-ul, reconstruirile incrementale și rezolvarea importurilor: **[Configurare](../USER_GUIDE.md)**.

---

## Configurarea echipei

Comiteți sau partajați graful pentru ca întreaga echipă să interogheze același context și revizuiți pull request-urile cu context de graf. Vedeți **[Partajați contextul cu echipa](../USER_GUIDE.md)** și **[Revizuiți pull request-urile](../USER_GUIDE.md)**.

---

## Folosirea directă a grafului

Dincolo de asistentul vostru AI, interogați `graph.json` direct din CLI cu `syag query`, `syag path` și `syag explain`. Un nume care se potrivește cu mai multe noduri este refuzat, cu candidații listați în loc de ghicit. Scripturile pot citi rezultatul din codul de ieșire: `0` un răspuns, `3` un nume ambiguu, `4` niciun nod care se potrivește. Vedeți **[Puneți întrebări mai bune despre graf](../USER_GUIDE.md)** și **[referința de interogare](../USER_GUIDE.md)**.

---

## Variabile de mediu

Backend-urile, cheile API, comportamentul hook-urilor și reglajele sunt controlate de variabile de mediu. Tabel complet: **[Configurare](../USER_GUIDE.md)**.

---

## Confidențialitate

- **Fișiere de cod**: procesate local prin tree-sitter. Nimic nu părăsește mașina voastră. Un corpus format doar din cod nu necesită cheie API: `syag extract` rulează complet offline. Pe un repo mixt, adăugați `--code-only` pentru a indexa doar codul și a sări peste documentele/PDF-urile/imaginile care altfel ar avea nevoie de un LLM.
- **Video / audio**: transcrise local cu faster-whisper. Nimic nu părăsește mașina voastră.
- **Documente, PDF-uri, imagini**: trimise asistentului vostru AI pentru extracție semantică (prin skill-ul `/syag`, folosind orice model rulează sesiunea voastră IDE). `syag extract` în mod headless necesită `GEMINI_API_KEY` / `GOOGLE_API_KEY` (Gemini), `MOONSHOT_API_KEY` (Kimi), `ANTHROPIC_API_KEY` (Claude), `OPENAI_API_KEY` (OpenAI), `DEEPSEEK_API_KEY` (DeepSeek), o instanță Ollama în funcțiune (`OLLAMA_BASE_URL`), credențiale AWS prin lanțul standard de furnizori (Bedrock - nu e nevoie de cheie API, folosește IAM), sau binarul CLI `claude` (Claude Code - nu e nevoie de cheie API, folosește abonamentul vostru Claude). Opțiunea `--dedup-llm` folosește aceeași cheie.
- **Rezidența datelor**: `syag extract` detectează automat ce furnizor să folosească pe baza cheii API setate (prioritate: Gemini → Kimi → Claude → OpenAI → DeepSeek → Azure → Bedrock → Ollama). Pentru cod cu cerințe de rezidență a datelor, folosiți `--backend ollama` (complet local) sau transmiteți o opțiune `--backend` explicită. Kimi (`MOONSHOT_API_KEY`) rutează către serverele Moonshot AI din China.
- **Fără telemetrie**, fără urmărirea utilizării, fără analitică.
- **Jurnalizarea interogărilor**: fiecare apel `syag query`, `syag path`, `syag explain` și MCP `query_graph` este jurnalizat în `~/.cache/syag-queries.log` în format JSON Lines (marcaj de timp, întrebare, corpus, noduri returnate, durată). Răspunsurile complete de subgraf **nu** sunt stocate în mod implicit. Setați `SYAG_QUERY_LOG_DISABLE=1` pentru a renunța, sau `SYAG_QUERY_LOG=/dev/null` pentru a reduce la tăcere fără a dezactiva calea de cod.

---

## Depanare

Probleme uzuale de instalare și extracție și soluțiile lor: **[Depanare](../USER_GUIDE.md)**.

---

## Referința completă a comenzilor

Fiecare comandă și opțiune, cu exemple: **[Referința CLI](../USER_GUIDE.md)**.

---

## Reference additions

See [the full technical reference](../REFERENCE.md) for additional labeling limits, query configuration, the latest CLI options and examples. Hosted features are outside the local release. The original translated technical material is adapted from the licensed donor; native-language review is pending. The bare install command defaults to Claude Code; select your platform explicitly. Set SYAG_BACKEND=none for deterministic code-only use, because a backend can be auto-detected. Prefer the local guide for the current tested workflow.
