# Syag — Avvio rapido

Syag trasforma codice sorgente e documenti locali in un grafo di conoscenza interrogabile per sviluppatori e assistenti di programmazione.

## Installazione

Installa Git e uv. Il pacchetto non è ancora pubblicato su PyPI; usa la fonte ufficiale.

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"
syag --help
~~~

## Analisi locale

Nella cartella del progetto imposta il backend su none. L’analisi del codice non richiede modelli o API a pagamento.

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

## Ricerca e integrazione

Sostituisci i nomi delle funzioni con quelli del tuo progetto e scegli solo l’integrazione necessaria. Verifica i risultati.

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## Altre informazioni

Per i documenti puoi configurare Ollama in locale. La guida completa descrive MCP, esportazioni, aggiornamenti e privacy. Il sito e il servizio ospitato non sono ancora inclusi.

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)

---

## What it does

Ciò che ottieni da subito:

| Capacità | Ciò che ottieni |
|---|---|
| **Componenti più connessi** | I concetti attraverso cui passa tutto — gli hub del grafo (detti anche *god nodes*) |
| **Sottosistemi** | Il grafo suddiviso in gruppi coesi (Leiden *comunità*), ciascuno con un'etichetta senza LLM |
| **Collegamenti tra file** | `calls` / `imports` / `inherits` / `mixes_in` risolti attraverso ~40 linguaggi tramite l'AST di tree-sitter |
| **Query, path, explain** | Fai una domanda, traccia il percorso tra due cose o spiega un concetto, il tutto su `graph.json` |
| **Motivazioni + rif. doc** | I commenti `# NOTE:` / `# WHY:` e le citazioni ADR/RFC diventano nodi di prima classe collegati al codice |
| **Oltre il codice** | Documenti, PDF, immagini e video/audio vengono mappati tutti nello stesso grafo |
| **Local-first** | Il codice viene analizzato localmente con tree-sitter (nessun LLM, nulla lascia la tua macchina); solo la passata semantica su documenti/media chiama un backend, e solo se ne configuri uno |

---

## Quando ricorrere a Syag

Ricorri al grafo quando devi capire una codebase, non solo leggerla da cima a fondo:

| Situazione | Cosa chiedere a Syag |
|---|---|
| Entrare in un progetto sconosciuto | «Spiega come sono collegati i componenti principali.» |
| Modificare un componente condiviso | «Traccia i suoi chiamanti e le sue dipendenze.» |
| Indagare su un bug | «Mostra il percorso tra questo endpoint e l'archiviazione.» |
| Tornare su un lavoro precedente | «Trova le decisioni di progettazione e le note pertinenti.» |

---

## Prerequisites

| Requisito | Minimo | Verifica | Installa |
|---|---|---|---|
| Python | 3.11.5–3.14 | `python --version` | [python.org](https://www.python.org/downloads/) |
| uv *(consigliato)* | qualsiasi | `uv --version` | `curl -LsSf https://astral.sh/uv/install.sh \| sh` |
| pipx *(alternativa)* | qualsiasi | `pipx --version` | `pip install pipx` |

**Installazione rapida su macOS (Homebrew):**
```bash
brew install python@3.12 uv
```

**Installazione rapida su Windows:**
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

Poi esegui `syag install` una volta. Rileva quale assistente usi e registra la skill, così non c'è alcuna configurazione per singolo assistente. Apri il tuo assistente IA e digita `/syag .`

Per installare la skill dell'assistente nel repository corrente anziché nel tuo
profilo utente, aggiungi `--project`:

```bash
syag install --project
syag install --project --platform codex
```

Le installazioni con ambito di progetto scrivono sotto la directory corrente, ad esempio
`.claude/skills/syag/SKILL.md` o `.agents/skills/syag/SKILL.md` (più un
sidecar `references/` che la skill carica su richiesta), e
stampano un suggerimento `git add` per i file che possono essere committati.
I comandi per piattaforma che supportano le installazioni con ambito di progetto accettano lo stesso flag,
ad esempio `syag claude install --project` o `syag codex install --project`.

> [!TIP]
> Ti imbatti in `command not found`, un problema `pip` su Mac/Windows, il quoting di PowerShell, l'uso di `uvx`, stranezze del PATH nei git-hook o la modalità strict? Vedi **[Installation](../USER_GUIDE.md)** e **[Troubleshooting](../USER_GUIDE.md)**.

<details>
<summary><b>Pick your platform</b> (20+ assistants, click to expand)</summary>

| Piattaforma | Comando di installazione |
|----------|----------------|
| Claude Code (Linux/Mac) | `syag install` |
| Claude Code (Windows) | `syag install` (rilevato automaticamente) o `syag install --platform windows` |
| CodeBuddy | `syag install --platform codebuddy` |
| Codex | `syag install --platform codex` (invocalo con `$syag`) |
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
| Agent Skills (multi-framework) | `syag install --platform agents` (alias `--platform skills`) |
| Kiro IDE/CLI | `syag kiro install` |
| Pi coding agent | `syag install --platform pi`, più `syag pi guard install` per il guard nativo |
| Cursor | `syag cursor install` |
| Devin CLI | `syag devin install` |
| Google Antigravity | `syag antigravity install` |

Gli utenti di Codex hanno anche bisogno di `multi_agent = true` sotto `[features]` in `~/.codex/config.toml` per l'estrazione parallela. CodeBuddy usa lo stesso meccanismo di strumento Agent e hook PreToolUse di Claude Code. Factory Droid usa lo strumento `Task` per il dispatch parallelo dei subagenti. OpenClaw e Aider usano l'estrazione sequenziale (il supporto agli agenti paralleli è ancora agli inizi su quelle piattaforme). Trae usa lo strumento Agent per il dispatch parallelo dei subagenti e **non** supporta gli hook `PreToolUse`, quindi AGENTS.md è il meccanismo sempre attivo.

`--platform agents` (alias `--platform skills`) punta alle posizioni generiche multi-framework di [Agent-Skills](https://github.com/anthropics/skills): il `~/.agents/skills/` globale dell'utente previsto dalla specifica (letto da `npx skills` e dai framework conformi alla specifica) per un'installazione globale, e `./.agents/skills/` per un'installazione di progetto (`--project`). Il semplice `syag install` resta mono-piattaforma (Claude Code) per scelta progettuale: usa la piattaforma denominata `agents` quando vuoi che la skill sia individuabile da qualsiasi framework che legge `.agents/skills`.

Pi non ha un hook `PreToolUse`, quindi `syag pi guard install` registra un'estensione Pi nativa (tramite il comando `pi install <package directory>` di Pi) che esegue il `syag hook-guard` installato prima delle chiamate `read`, `grep`, `find` e di tipo ricerca `bash` di Pi. Le decisioni su grafo fresco/obsoleto e il rifiuto una-tantum-per-sessione delle letture indicizzate con `SYAG_HOOK_STRICT=1` provengono dalla stessa policy, così Pi corrisponde al comportamento degli hook di Claude Code; la guida arriva come messaggio di indirizzamento `<system-reminder source="syag">`. Richiede Pi 0.58.4 o più recente: le versioni precedenti lasciano che un messaggio di indirizzamento salti il resto di un batch di chiamate a strumenti in parallelo. Il pacchetto è incluso nell'installazione di Syag, quindi installa Syag in modo persistente (`uv tool install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` o `pipx install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"`, non `uvx`), riavvia Pi dopo l'installazione o l'aggiornamento, e rimuovilo con `syag pi guard uninstall`. Vengono ispezionati solo i target di file locali; l'hook ha bisogno di `syag` su una voce `PATH` assoluta esterna al progetto, è limitato a una chiamata di due secondi, 256 KiB in ingresso/64 KiB in uscita, e fallisce in modo aperto. Lo stesso pacchetto si carica anche in [Oh My Pi](https://github.com/can1357/oh-my-pi): `omp plugin install "$(syag pi guard path)"`. Il percorso registrato contiene la versione di Python e il venv, quindi riesegui `syag pi guard install` dopo aver cambiato l'uno o l'altro, e rimuovi la vecchia voce con `pi remove <old path>`.

> Codex usa `$syag` invece di `/syag`.

</details>

<details>
<summary><b>Optional extras</b> (install only what you need)</summary>

| Extra | Cosa aggiunge | Installa |
|---|---|---|
| `pdf` | Estrazione da PDF | `uv tool install "syag[pdf] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `office` | Supporto per `.docx` e `.xlsx` | `uv tool install "syag[office] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `google` | Rendering di Google Sheets | `uv tool install "syag[google] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `video` | Trascrizione video/audio (faster-whisper + yt-dlp) | `uv tool install "syag[video] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `mcp` | Server MCP stdio | `uv tool install "syag[mcp] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `neo4j` | Supporto al push su Neo4j | `uv tool install "syag[neo4j] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `falkordb` | Supporto al push su FalkorDB | `uv tool install "syag[falkordb] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `svg` | Esportazione del grafo in SVG | `uv tool install "syag[svg] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `leiden` | Rilevamento di comunità Leiden (graspologic su Python < 3.13; backend nativo su 3.13+) | `uv tool install "syag[leiden] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `ollama` | Inferenza locale con Ollama | `uv tool install "syag[ollama] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `openai` | API OpenAI / compatibili con OpenAI | `uv tool install "syag[openai] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `gemini` | API Google Gemini | `uv tool install "syag[gemini] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `anthropic` | API Anthropic Claude (`--backend claude`, usa `ANTHROPIC_API_KEY`) | `uv tool install "syag[anthropic] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `bedrock` | AWS Bedrock (usa IAM, nessuna chiave API) | `uv tool install "syag[bedrock] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `azure` | Azure OpenAI Service (`--backend azure`, usa `AZURE_OPENAI_API_KEY` + `AZURE_OPENAI_ENDPOINT`) | `uv tool install "syag[openai] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `sql` | Estrazione di schemi SQL | `uv tool install "syag[sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `postgres` | Introspezione live di PostgreSQL (`--postgres DSN`) | `uv tool install "syag[postgres] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `dm` | Estrazione AST di BYOND DreamMaker `.dm`/`.dme` (può richiedere un compilatore C + `python3-dev` se nessun wheel corrisponde alla tua piattaforma) | `uv tool install "syag[dm] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `terraform` | Estrazione AST di Terraform / HCL `.tf`/`.tfvars`/`.hcl` | `uv tool install "syag[terraform] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `pascal` | Estrazione AST di Pascal / Delphi `.pas`/`.dpr`/`.dpk`/`.inc` (archi `calls`/`inherits` più accurati; ripiega su un estrattore regex quando assente) | `uv tool install "syag[pascal] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `ocaml` | Estrazione AST di OCaml `.ml`/`.mli` | `uv tool install "syag[ocaml] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `commonlisp` | Estrazione AST di Common Lisp `.lisp`/`.cl`/`.lsp`/`.asd` | `uv tool install "syag[commonlisp] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `robot` | Estrazione di Robot Framework `.robot`/`.resource` (suite, casi di test, keyword, archi di chiamata a keyword e di importazione di risorse/librerie) | `uv tool install "syag[robot] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `chinese` | Segmentazione delle query in cinese (jieba) | `uv tool install "syag[chinese] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `all` | Tutto quanto sopra | `uv tool install "syag[all] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |

</details>

---

## Make your assistant always use the graph

Esegui questo una volta nel tuo progetto dopo aver costruito un grafo:

Esegui `syag <platform> install` una volta nel tuo progetto, ad esempio `syag claude install` o `syag codex install` (oppure `syag install --platform <name>`).

Questo scrive un piccolo file di configurazione che indica al tuo assistente di consultare il grafo della conoscenza per le domande sulla base di codice, preferendo query mirate come `syag query "<question>"` alla lettura dell'intero report o al grep di file grezzi.

- **Piattaforme con hook** (Claude Code, Gemini CLI): un hook si attiva automaticamente prima delle chiamate a strumenti di tipo ricerca (e, su Claude Code, prima di leggere i file sorgente uno per uno tramite gli strumenti Read/Glob) e indirizza il tuo assistente verso il percorso del grafo.
- **Piattaforme con file di istruzioni** (Codex, OpenCode, Cursor, ecc.): file di istruzioni persistenti (`AGENTS.md`, `.cursor/rules/`, ecc.) forniscono la stessa guida query-first.

`GRAPH_REPORT.md` resta disponibile per una revisione ampia dell'architettura.

Quali file esattamente scrive ciascuna piattaforma (il `CODEBUDDY.md` + hook `PreToolUse` di CodeBuddy, l'`AGENTS.md` di Codex, il plugin nativo `.kilo` di Kilo, la regola `alwaysApply` di Cursor e così via) è trattato in **[Always-on setup](../USER_GUIDE.md)**.

Per rimuovere syag da tutte le piattaforme in una volta: `syag uninstall` (aggiungi `--purge` per eliminare anche `syag-out/`). Oppure usa il comando per piattaforma (ad es. `syag claude uninstall`).

### CLI skills or MCP instructions?

Le istruzioni installate da `syag install` e quelle fornite con una connessione MCP di Syag descrivono modi diversi di interrogare un grafo:

| Configurazione | Guida da usare | Accesso alle query |
|---|---|---|
| CLI locale e skill dell'assistente installata | Le istruzioni della piattaforma scritte da `syag install` | Esegui `syag query`, `syag path` e `syag explain` sul grafo locale (`syag-out/` per impostazione predefinita). |
| Server MCP di Syag connesso | Le istruzioni della connessione e gli strumenti elencati da quel server | Chiama gli strumenti MCP elencati sul grafo servito da quella connessione. I nomi e le descrizioni degli strumenti provengono dal server. |

Entrambi incoraggiano query mirate sul grafo prima di ricerche ampie nella fonte. Scegli le istruzioni che corrispondono agli strumenti a cui il tuo assistente può effettivamente accedere; nessuno dei due blocchi stabilisce una regola di precedenza universale per i file di istruzioni del tuo assistente. Se usi entrambe le integrazioni, individua quale grafo interroga ciascuna e scegli un percorso di query primario invece di copiare due blocchi di istruzioni incondizionati in `AGENTS.md`.

`syag install` installa l'integrazione locale dell'assistente; non stabilisce una connessione MCP. Un client MCP non ha bisogno di eseguire query CLI locali per usare il suo server connesso. Un server ospitato localmente ha comunque bisogno della propria installazione di Syag e del proprio grafo, mentre una connessione ospitata può servire un grafo che non è presente nella directory di lavoro del client. Se gli strumenti attesi mancano, controlla la relativa installazione CLI o connessione MCP invece di trattare le istruzioni dell'altra configurazione come intercambiabili.

---

## Connetti il tuo assistente tramite MCP

Install the local MCP extra from the official source. Configure the client with the absolute path to the installed `syag-mcp` executable and `--graph /absolute/project/syag-out/graph.json`. No hosted account is required. For OpenCode 2.x, see the [release notes](https://github.com/TheHalfMoon/Syag/releases/tag/v0.1.0) and the local guide.

| Strumento | Cosa fa |
|---|---|
| `query_graph` | Poni una domanda in linguaggio naturale e ricevi il sottografo pertinente |
| `shortest_path` | Traccia come due nodi si collegano |
| `get_node` / `get_neighbors` | Cerca un nodo e ciò con cui è in contatto |
| `get_community` / `god_nodes` | Comunità rilevate e gli hub più connessi |
| `get_section` | Leggi una regione etichettata del grafo |
| `graph_stats` | Dimensione, linguaggi e ripartizione degli archi del grafo |

Il server espone anche strumenti per le PR (`list_prs`, `get_pr_impact`, `triage_prs`) così il tuo assistente può revisionare le pull request con il contesto del grafo.

---

## What's in the report

`GRAPH_REPORT.md` riassume i componenti più connessi, i sottosistemi e i percorsi chiave per una revisione ampia dell'architettura. Come viene costruito il grafo e cosa contiene: **[How syag works](../USER_GUIDE.md)**.

---

## What files it handles: ~40 languages

syag analizza ~40 linguaggi di programmazione localmente con l'AST di tree-sitter, e mappa documenti, PDF, immagini e audio/video tramite una passata semantica opzionale. Elenco completo: **[Supported inputs](../USER_GUIDE.md)**.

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

Vedi il [riferimento completo dei comandi](#full-command-reference) più sotto.

---

## Ignoring files

syag rispetta `.gitignore` e supporta i pattern `--exclude` e un file di progetto `.syagignore`. Dettagli: **[Configuration](../USER_GUIDE.md)**.

## Project configuration

Crea un `.syagrc` nella radice della scansione per le impostazioni che appartengono al progetto anziché a una singola esecuzione. Un `key=value` per riga; le righe che iniziano con `#` sono commenti.

**Estensioni ambigue.** Alcune estensioni indicano linguaggi diversi in progetti diversi: `.inc` è PHP su pfSense, Pascal in un albero Delphi, SQL o assembly altrove; `.h` è C o C++; `.m` è Objective-C o MATLAB. syag deve scegliere un unico default globale, e quando sceglie male il file non fallisce: viene analizzato come il linguaggio sbagliato e produce una manciata di nodi incidentali, così il grafo sembra popolato mentre i simboli reali mancano. Dichiara cosa significa l'estensione nel tuo repo:

```
# .syagrc
# A language name:
language.inc=php
# Or an extension syag already knows:
language.tpl=.ts
# Baked into the git hooks (see Team setup):
viz_node_limit=0
```

La dichiarazione fluisce attraverso la classificazione, la selezione dell'estrattore, la grammatica e la risoluzione, le importazioni, `syag watch` e la cache AST (un file rianalizzato con un linguaggio diverso non riutilizza mai la vecchia voce), e lo stesso `.syagrc` viene letto da `extract`, `update`, dagli hook, dal server MCP e dalla skill `/syag`. Un errore di battitura viene segnalato una volta su stderr e la scansione continua con i default. Come le dichiarazioni interagiscono con il caching, le ricostruzioni incrementali e la risoluzione delle importazioni: **[Configuration](../USER_GUIDE.md)**.

---

## Team setup

Esegui il commit o condividi il grafo in modo che tutto il tuo team interroghi lo stesso contesto, e revisiona le pull request con il contesto del grafo. Vedi **[Share context with your team](../USER_GUIDE.md)** e **[Review pull requests](../USER_GUIDE.md)**.

---

## Using the graph directly

Oltre al tuo assistente IA, interroga `graph.json` direttamente dalla CLI con `syag query`, `syag path` e `syag explain`. Un nome che corrisponde a più nodi viene rifiutato con l'elenco dei candidati anziché indovinato. Gli script possono leggere l'esito dal codice di uscita: `0` una risposta, `3` un nome ambiguo, `4` nessun nodo corrispondente. Vedi **[Ask better graph questions](../USER_GUIDE.md)** e il **[query reference](../USER_GUIDE.md)**.

---

## Environment variables

Backend, chiavi API, comportamento degli hook e regolazioni sono controllati da variabili d'ambiente. Tabella completa: **[Configuration](../USER_GUIDE.md)**.

---

## Privacy

- **File di codice**: elaborati localmente tramite tree-sitter. Nulla lascia la tua macchina. Un corpus di solo codice non richiede alcuna chiave API: `syag extract` gira interamente offline. Su un repo misto, aggiungi `--code-only` per indicizzare solo il codice e saltare i documenti/PDF/immagini che altrimenti richiederebbero un LLM.
- **Video / audio**: trascritti localmente con faster-whisper. Nulla lascia la tua macchina.
- **Documenti, PDF, immagini**: inviati al tuo assistente IA per l'estrazione semantica (tramite la skill `/syag`, usando qualunque modello esegua la tua sessione IDE). In modalità headless, `syag extract` richiede `GEMINI_API_KEY` / `GOOGLE_API_KEY` (Gemini), `MOONSHOT_API_KEY` (Kimi), `ANTHROPIC_API_KEY` (Claude), `OPENAI_API_KEY` (OpenAI), `DEEPSEEK_API_KEY` (DeepSeek), un'istanza Ollama in esecuzione (`OLLAMA_BASE_URL`), credenziali AWS tramite la catena di provider standard (Bedrock: nessuna chiave API necessaria, usa IAM), o il binario CLI `claude` (Claude Code: nessuna chiave API necessaria, usa il tuo abbonamento Claude). Il flag `--dedup-llm` usa la stessa chiave.
- **Residenza dei dati**: `syag extract` rileva automaticamente quale provider usare in base a quale chiave API è impostata (priorità: Gemini → Kimi → Claude → OpenAI → DeepSeek → Azure → Bedrock → Ollama). Per codice con requisiti di residenza dei dati, usa `--backend ollama` (interamente locale) o passa un flag `--backend` esplicito. Kimi (`MOONSHOT_API_KEY`) instrada ai server di Moonshot AI in Cina.
- **Nessuna telemetria**, nessun tracciamento dell'uso, nessuna analitica.
- **Logging delle query**: ogni chiamata `syag query`, `syag path`, `syag explain` e MCP `query_graph` viene registrata in `~/.cache/syag-queries.log` in formato JSON Lines (timestamp, domanda, corpus, nodi restituiti, durata). Le risposte complete del sottografo **non** vengono memorizzate per impostazione predefinita. Imposta `SYAG_QUERY_LOG_DISABLE=1` per disattivare, o `SYAG_QUERY_LOG=/dev/null` per silenziarlo senza disabilitare il percorso di codice.

---

## Troubleshooting

Problemi comuni di installazione ed estrazione e le relative soluzioni: **[Troubleshooting](../USER_GUIDE.md)**.

---

## Full command reference

Ogni comando e flag, con esempi: **[CLI reference](../USER_GUIDE.md)**.

---

## Reference additions

See [the full technical reference](../REFERENCE.md) for additional labeling limits, query configuration, the latest CLI options and examples. Hosted features are outside the local release. The original translated technical material is adapted from the licensed donor; native-language review is pending. The bare install command defaults to Claude Code; select your platform explicitly. Set SYAG_BACKEND=none for deterministic code-only use, because a backend can be auto-detected. Prefer the local guide for the current tested workflow.
