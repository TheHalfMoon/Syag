# Syag — Mabilis na pagsisimula

Ginagawang nahahanap na knowledge graph ng Syag ang lokal na source code at mga dokumento para sa mga developer at coding assistant.

## Pag-install

I-install ang Git at uv. Hindi pa nailalathala ang package sa PyPI; gamitin ang opisyal na source.

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"
syag --help
~~~

## Lokal na pagsusuri

Sa folder ng proyekto, itakda ang backend sa none. Hindi kailangan ng modelo o bayad na API para sa pagsusuri ng code.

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

## Paghahanap at integrasyon

Palitan ang mga pangalan ng function ayon sa proyekto at piliin lamang ang kinakailangang integrasyon. Suriin ang mga resulta.

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## Karagdagang impormasyon

Maaaring i-configure ang lokal na Ollama para sa mga dokumento. Saklaw ng buong gabay ang MCP, export, update at privacy. Hindi pa kasama ang website at hosted service.

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)

---

## Ano ang ginagawa nito

Ang makukuha mo nang out of the box:

| Kakayahan | Ano ang makukuha mo |
|---|---|
| **Pinaka-nakakonektang mga component** | Ang mga konseptong dinadaluyan ng lahat — ang mga hub ng graph (tinatawag ding *god nodes*) |
| **Mga subsystem** | Ang graph na hinati sa magkakaugnay na mga grupo (Leiden *community*), bawat isa ay may label na walang LLM |
| **Cross-file links** | `calls` / `imports` / `inherits` / `mixes_in` na nireresolba sa ~40 na wika sa pamamagitan ng tree-sitter AST |
| **Query, path, explain** | Magtanong, subaybayan ang landas sa pagitan ng dalawang bagay, o ipaliwanag ang isang konsepto, lahat laban sa `graph.json` |
| **Rationale + doc refs** | Ang mga komentong `# NOTE:` / `# WHY:` at mga sitas na ADR/RFC ay nagiging first-class na node na naka-link sa code |
| **Lampas sa code** | Ang docs, PDF, mga larawan, at video/audio ay lahat nag-mamapa sa iisang graph |
| **Local-first** | Ang code ay pini-parse nang lokal gamit ang tree-sitter (walang LLM, walang umaalis sa iyong makina); tanging ang semantikong pass sa docs/media ang tumatawag ng backend, at tanging kung mag-configure ka ng isa |

---

## Kailan gagamitin ang Syag

Gamitin ang graph kapag kailangan mong unawain ang isang codebase, hindi lang basahin ito:

| Sitwasyon | Ano ang itatanong sa Syag |
|---|---|
| Sumali sa isang hindi pamilyar na proyekto | "Ipaliwanag kung paano nag-uugnay ang mga pangunahing component." |
| Pagbabago ng isang shared na component | "Subaybayan ang mga caller at dependency nito." |
| Pag-iimbestiga ng isang bug | "Ipakita ang landas sa pagitan ng endpoint na ito at storage." |
| Pagbabalik sa dating gawa | "Hanapin ang kaugnay na design decisions at mga tala." |

---

## Mga kinakailangan

| Kinakailangan | Minimum | Suriin | Install |
|---|---|---|---|
| Python | 3.11.5–3.14 | `python --version` | [python.org](https://www.python.org/downloads/) |
| uv *(inirerekomenda)* | kahit ano | `uv --version` | `curl -LsSf https://astral.sh/uv/install.sh \| sh` |
| pipx *(alternatibo)* | kahit ano | `pipx --version` | `pip install pipx` |

**macOS mabilis na install (Homebrew):**
```bash
brew install python@3.12 uv
```

**Windows mabilis na install:**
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

Pagkatapos ay patakbuhin ang `syag install` nang isang beses. Natutukoy nito kung aling assistant ang iyong pinapatakbo at nirerehistro ang skill, kaya walang per-assistant na setup. Buksan ang iyong AI assistant at i-type ang `/syag .`

Upang i-install ang assistant skill sa kasalukuyang repository sa halip na sa iyong user
profile, idagdag ang `--project`:

```bash
syag install --project
syag install --project --platform codex
```

Ang mga naka-scope sa proyekto na install ay nagsusulat sa ilalim ng kasalukuyang direktoryo, halimbawa
`.claude/skills/syag/SKILL.md` o `.agents/skills/syag/SKILL.md` (kasama ang isang
`references/` sidecar na nilo-load ng skill kapag kailangan), at
nagpi-print ng isang `git add` na pahiwatig para sa mga file na maaaring i-commit.
Ang mga per-platform na utos na sumusuporta sa mga naka-scope sa proyekto na install ay tumatanggap ng parehong flag,
halimbawa `syag claude install --project` o `syag codex install --project`.

> [!TIP]
> Nauumpog sa `command not found`, isang isyu ng `pip`-sa-Mac/Windows, PowerShell quoting, `uvx` na paggamit, mga quirk ng git-hook PATH, o strict mode? Tingnan ang **[Installation](../USER_GUIDE.md)** at **[Troubleshooting](../USER_GUIDE.md)**.

<details>
<summary><b>Piliin ang iyong platform</b> (20+ assistants, i-click upang palawakin)</summary>

| Platform | Install command |
|----------|----------------|
| Claude Code (Linux/Mac) | `syag install` |
| Claude Code (Windows) | `syag install` (auto-detected) or `syag install --platform windows` |
| CodeBuddy | `syag install --platform codebuddy` |
| Codex | `syag install --platform codex` (tawagin gamit ang `$syag`) |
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

Kailangan din ng mga user ng Codex ng `multi_agent = true` sa ilalim ng `[features]` sa `~/.codex/config.toml` para sa parallel na extraction. Ang CodeBuddy ay gumagamit ng parehong Agent tool at PreToolUse hook mechanism gaya ng Claude Code. Ang Factory Droid ay gumagamit ng `Task` tool para sa parallel na pagpapadala ng subagent. Ang OpenClaw at Aider ay gumagamit ng sequential na extraction (ang parallel agent support ay maaga pa sa mga platform na iyon). Ang Trae ay gumagamit ng Agent tool para sa parallel na pagpapadala ng subagent at **hindi** sumusuporta sa mga `PreToolUse` hook, kaya ang AGENTS.md ang laging-nakabukas na mekanismo.

Ang `--platform agents` (alias `--platform skills`) ay tumutukoy sa generic na cross-framework na [Agent-Skills](https://github.com/anthropics/skills) na mga lokasyon: ang user-global na `~/.agents/skills/` ng spec (binabasa ng `npx skills` at mga spec-compliant na framework) para sa isang global na install, at ang `./.agents/skills/` para sa isang proyekto (`--project`) na install. Ang hubad na `syag install` ay nananatiling single-platform (Claude Code) sa disenyo: gamitin ang pinangalanang `agents` na platform kapag gusto mong matuklasan ang skill ng anumang framework na nagbabasa ng `.agents/skills`.

Ang Pi ay walang `PreToolUse` hook, kaya ang `syag pi guard install` ay nagrerehistro ng isang native na Pi extension (sa pamamagitan ng sariling `pi install <package directory>` ng Pi) na nagpapatakbo ng naka-install na `syag hook-guard` bago ang mga `read`, `grep`, `find` at search-style na `bash` na tawag ng Pi. Ang mga desisyon sa sariwa/luma na graph at ang `SYAG_HOOK_STRICT=1` na minsan-kada-sesyon na pagtanggi sa indexed-read ay nagmumula sa parehong policy na iyon, kaya tumutugma ang Pi sa hook behavior ng Claude Code; ang gabay ay dumarating bilang isang `<system-reminder source="syag">` na steering message. Kailangan nito ng Pi 0.58.4 o mas bago: ang mga naunang bersyon ay hinahayaan ang isang steering message na laktawan ang natitirang bahagi ng isang parallel tool-call batch. Ang package ay naka-ship sa loob ng Syag installation, kaya i-install ang Syag nang permanente (`uv tool install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` o `pipx install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"`, hindi `uvx`), i-restart ang Pi pagkatapos mag-install o mag-upgrade, at alisin ito gamit ang `syag pi guard uninstall`. Tanging ang mga lokal na file target ang sinusuri; kailangan ng hook ng `syag` sa isang absolute na `PATH` entry sa labas ng proyekto, nakatakda sa isang dalawang-segundo, 256 KiB-in/64 KiB-out na tawag, at fails open. Ang parehong package ay naglo-load din sa [Oh My Pi](https://github.com/can1357/oh-my-pi): `omp plugin install "$(syag pi guard path)"`. Ang nakarehistrong path ay naglalaman ng bersyon ng Python at venv, kaya muling patakbuhin ang `syag pi guard install` pagkatapos baguhin ang alinman, at alisin ang lumang entry gamit ang `pi remove <old path>`.

> Ang Codex ay gumagamit ng `$syag` sa halip na `/syag`.

</details>

<details>
<summary><b>Mga opsyonal na extra</b> (i-install lamang ang kailangan mo)</summary>

| Extra | Ano ang idinadagdag nito | Install |
|---|---|---|
| `pdf` | PDF extraction | `uv tool install "syag[pdf] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `office` | `.docx` and `.xlsx` support | `uv tool install "syag[office] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `google` | Google Sheets rendering | `uv tool install "syag[google] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `video` | Video/audio transcription (faster-whisper + yt-dlp) | `uv tool install "syag[video] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `mcp` | MCP stdio server | `uv tool install "syag[mcp] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `neo4j` | Neo4j push support | `uv tool install "syag[neo4j] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `falkordb` | FalkorDB push support | `uv tool install "syag[falkordb] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `svg` | SVG graph export | `uv tool install "syag[svg] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `leiden` | Leiden community detection (graspologic on Python < 3.13; native backend on 3.13+) | `uv tool install "syag[leiden] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `ollama` | Ollama local inference | `uv tool install "syag[ollama] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `openai` | OpenAI / OpenAI-compatible APIs | `uv tool install "syag[openai] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `gemini` | Google Gemini API | `uv tool install "syag[gemini] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `anthropic` | Anthropic Claude API (`--backend claude`, uses `ANTHROPIC_API_KEY`) | `uv tool install "syag[anthropic] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `bedrock` | AWS Bedrock (uses IAM, no API key) | `uv tool install "syag[bedrock] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `azure` | Azure OpenAI Service (`--backend azure`, uses `AZURE_OPENAI_API_KEY` + `AZURE_OPENAI_ENDPOINT`) | `uv tool install "syag[openai] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `sql` | SQL schema extraction | `uv tool install "syag[sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `postgres` | Live PostgreSQL introspection (`--postgres DSN`) | `uv tool install "syag[postgres] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `dm` | BYOND DreamMaker `.dm`/`.dme` AST extraction (may need a C compiler + `python3-dev` if no wheel matches your platform) | `uv tool install "syag[dm] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `terraform` | Terraform / HCL `.tf`/`.tfvars`/`.hcl` AST extraction | `uv tool install "syag[terraform] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `pascal` | Pascal / Delphi `.pas`/`.dpr`/`.dpk`/`.inc` AST extraction (more accurate `calls`/`inherits` edges; falls back to a regex extractor when absent) | `uv tool install "syag[pascal] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `ocaml` | OCaml `.ml`/`.mli` AST extraction | `uv tool install "syag[ocaml] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `commonlisp` | Common Lisp `.lisp`/`.cl`/`.lsp`/`.asd` AST extraction | `uv tool install "syag[commonlisp] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `robot` | Robot Framework `.robot`/`.resource` extraction (suites, test cases, keywords, keyword-call and resource/library import edges) | `uv tool install "syag[robot] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `chinese` | Chinese query segmentation (jieba) | `uv tool install "syag[chinese] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `all` | Everything above | `uv tool install "syag[all] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |

</details>

---

## Gawing laging gamitin ng iyong assistant ang graph

Patakbuhin ito nang isang beses sa iyong proyekto pagkatapos itayo ang isang graph:

Patakbuhin ang `syag <platform> install` nang isang beses sa iyong proyekto, halimbawa `syag claude install` o `syag codex install` (o `syag install --platform <name>`).

Nagsusulat ito ng maliit na config file na nagsasabi sa iyong assistant na kumonsulta sa knowledge graph para sa mga tanong tungkol sa codebase, na mas pinipili ang mga naka-scope na query gaya ng `syag query "<question>"` kaysa sa pagbabasa ng buong ulat o pag-grep ng mga hilaw na file.

- **Mga hook platform** (Claude Code, Gemini CLI): isang hook ang awtomatikong pumuputok bago ang mga search-style na tawag ng tool (at, sa Claude Code, bago basahin ang mga source file isa-isa sa pamamagitan ng Read/Glob na mga tool) at itinutulak ang iyong assistant patungo sa landas ng graph.
- **Mga instruction-file platform** (Codex, OpenCode, Cursor, atbp.): ang mga paulit-ulit na instruction file (`AGENTS.md`, `.cursor/rules/`, atbp.) ay nagbibigay ng parehong query-first na gabay.

Ang `GRAPH_REPORT.md` ay magagamit pa rin para sa malawak na pagsusuri ng arkitektura.

Kung aling mga file ang isinusulat ng bawat platform (ang `CODEBUDDY.md` + `PreToolUse` hook ng CodeBuddy, ang `AGENTS.md` ng Codex, ang native na `.kilo` plugin ng Kilo, ang `alwaysApply` na panuntunan ng Cursor, at iba pa) ay saklaw sa **[Always-on setup](../USER_GUIDE.md)**.

Upang alisin ang syag sa lahat ng platform nang sabay-sabay: `syag uninstall` (idagdag ang `--purge` upang tanggalin din ang `syag-out/`). O gamitin ang per-platform na utos (hal. `syag claude uninstall`).

### CLI skills o MCP instructions?

Ang mga instruksyong ini-install ng `syag install` at ang mga ibinibigay sa isang Syag MCP connection ay naglalarawan ng magkakaibang paraan ng pag-query ng isang graph:

| Setup | Gabay na gagamitin | Query access |
|---|---|---|
| Lokal na CLI at naka-install na assistant skill | Ang mga instruksyon ng platform na isinulat ng `syag install` | Patakbuhin ang `syag query`, `syag path`, at `syag explain` laban sa lokal na graph (`syag-out/` bilang default). |
| Nakakonektang Syag MCP server | Ang mga instruksyon ng koneksyon at ang mga tool na nakalista ng server na iyon | Tawagin ang mga nakalistang MCP tool laban sa graph na inihahain ng koneksyong iyon. Ang mga pangalan at paglalarawan ng tool ay nagmumula sa server. |

Parehong naghihikayat ng mga naka-scope na graph query bago ang malawak na source search. Piliin ang mga instruksyong tumutugma sa mga tool na talagang maa-access ng iyong assistant; walang bloke sa dalawa ang nagtatakda ng unibersal na panuntunan ng pagkakasunod para sa mga instruction file ng iyong assistant. Kung gumagamit ka ng parehong integrasyon, tukuyin kung aling graph ang ini-query ng bawat isa at pumili ng pangunahing landas ng query sa halip na kumopya ng dalawang hindi-kondisyonal na instruction block sa `AGENTS.md`.

Ini-install ng `syag install` ang lokal na assistant integration; hindi ito nagtatatag ng MCP connection. Ang isang MCP client ay hindi kailangang magpatakbo ng mga lokal na CLI query upang gamitin ang nakakonektang server nito. Ang isang lokal na naka-host na server ay kailangan pa rin ng sarili nitong Syag installation at graph, samantalang ang isang naka-host na koneksyon ay maaaring maghain ng isang graph na wala sa working directory ng client. Kung nawawala ang mga inaasahang tool, suriin ang kaugnay na CLI installation o MCP connection sa halip na ituring na mapagpapalit ang mga instruksyon ng kabilang setup.

---

## Ikonekta ang iyong agent sa pamamagitan ng MCP

Install the local MCP extra from the official source. Configure the client with the absolute path to the installed `syag-mcp` executable and `--graph /absolute/project/syag-out/graph.json`. No hosted account is required. For OpenCode 2.x, see the [release notes](https://github.com/TheHalfMoon/Syag/releases/tag/v0.1.0) and the local guide.

| Tool | Ano ang ginagawa nito |
|---|---|
| `query_graph` | Magtanong sa natural na wika, makuha ang kaugnay na subgraph |
| `shortest_path` | Subaybayan kung paano nag-uugnay ang dalawang node |
| `get_node` / `get_neighbors` | Hanapin ang isang node at kung ano ang nadadait nito |
| `get_community` / `god_nodes` | Mga natukoy na cluster at ang pinaka-nakakonektang mga hub |
| `get_section` | Basahin ang isang may-label na rehiyon ng graph |
| `graph_stats` | Laki, mga wika, at paghahati-hati ng edge ng graph |

Inilalantad din ng server ang PR tooling (`list_prs`, `get_pr_impact`, `triage_prs`) upang masuri ng iyong agent ang mga pull request na may konteksto ng graph.

---

## Ano ang nasa ulat

Binubuod ng `GRAPH_REPORT.md` ang mga pinaka-nakakonektang component, mga subsystem, at pangunahing landas para sa malawak na pagsusuri ng arkitektura. Kung paano itinatayo ang graph at kung ano ang nilalaman nito: **[Paano gumagana ang syag](../USER_GUIDE.md)**.

---

## Anong mga file ang hinahawakan nito: ~40 languages

Pini-parse ng syag ang ~40 na programming language nang lokal gamit ang tree-sitter AST, at imimapa ang docs, PDF, mga larawan, at audio/video sa pamamagitan ng isang opsyonal na semantikong pass. Buong listahan: **[Mga suportadong input](../USER_GUIDE.md)**.

---

## Mga karaniwang utos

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

Tingnan ang [buong command reference](#full-command-reference) sa ibaba.

---

## Pagpapabaya sa mga file

Iginagalang ng syag ang `.gitignore` at sumusuporta sa mga pattern na `--exclude` at isang proyektong `.syagignore`. Mga detalye: **[Configuration](../USER_GUIDE.md)**.

## Configuration ng proyekto

Gumawa ng isang `.syagrc` sa scan root para sa mga setting na pag-aari ng proyekto sa halip na ng isang run. Isang `key=value` kada linya; ang mga linyang nagsisimula sa `#` ay mga komento.

**Mga malabong extension.** May ilang extension na nangangahulugan ng magkakaibang wika sa magkakaibang proyekto: ang `.inc` ay PHP sa pfSense, Pascal sa isang Delphi tree, SQL o assembly sa iba; ang `.h` ay C o C++; ang `.m` ay Objective-C o MATLAB. Kailangang pumili ang syag ng isang global na default, at kapag maling napili nito ay hindi nabibigo ang file: pini-parse ito bilang maling wika at nagbubunga ng ilang paimbabaw na node, kaya mukhang populado ang graph habang nawawala ang mga tunay na simbolo. Ideklara kung ano ang ibig sabihin ng extension sa iyong repo:

```
# .syagrc
# A language name:
language.inc=php
# Or an extension syag already knows:
language.tpl=.ts
# Baked into the git hooks (see Team setup):
viz_node_limit=0
```

Ang deklarasyon ay dumadaloy sa klasipikasyon, pagpili ng extractor, grammar at resolution, imports, `syag watch`, at ang AST cache (ang isang file na muling pini-parse sa ilalim ng ibang wika ay hindi kailanman muling gumagamit ng lumang entry), at ang parehong `.syagrc` ay binabasa ng `extract`, `update`, ang mga hook, ang MCP server, at ang `/syag` na skill. Ang isang typo ay iniuulat nang isang beses sa stderr at ang scan ay nagpapatuloy gamit ang mga default. Kung paano nakikipag-ugnayan ang mga deklarasyon sa caching, incremental na rebuild, at import resolution: **[Configuration](../USER_GUIDE.md)**.

---

## Setup ng team

I-commit o ibahagi ang graph upang ang buong team mo ay nag-query ng parehong konteksto, at suriin ang mga pull request na may konteksto ng graph. Tingnan ang **[Ibahagi ang konteksto sa iyong team](../USER_GUIDE.md)** at **[Suriin ang mga pull request](../USER_GUIDE.md)**.

---

## Paggamit ng graph nang direkta

Lampas sa iyong AI assistant, i-query ang `graph.json` nang diretso mula sa CLI gamit ang `syag query`, `syag path`, at `syag explain`. Ang isang pangalan na tumutugma sa ilang node ay tinatanggihan kasama ang nakalistang mga kandidato sa halip na hulaan. Mababasa ng mga script ang resulta mula sa exit code: `0` isang sagot, `3` isang malabong pangalan, `4` walang tumutugmang node. Tingnan ang **[Magtanong ng mas mahusay na mga tanong sa graph](../USER_GUIDE.md)** at ang **[query reference](../USER_GUIDE.md)**.

---

## Mga environment variable

Ang mga backend, API key, hook behavior, at tuning ay kontrolado ng mga environment variable. Buong talahanayan: **[Configuration](../USER_GUIDE.md)**.

---

## Privacy

- **Mga code file**: pinoproseso nang lokal sa pamamagitan ng tree-sitter. Walang umaalis sa iyong makina. Ang isang code-only na corpus ay hindi nangangailangan ng API key: ang `syag extract` ay tumatakbo nang ganap na offline. Sa isang pinaghalong repo, idagdag ang `--code-only` upang i-index lamang ang code at laktawan ang docs/PDF/mga larawan na kung hindi ay mangangailangan ng LLM.
- **Video / audio**: nasa-transcribe nang lokal gamit ang faster-whisper. Walang umaalis sa iyong makina.
- **Docs, PDF, mga larawan**: ipinapadala sa iyong AI assistant para sa semantikong extraction (sa pamamagitan ng `/syag` na skill, gamit ang kahit anong modelo na pinapatakbo ng iyong IDE session). Ang headless na `syag extract` ay nangangailangan ng `GEMINI_API_KEY` / `GOOGLE_API_KEY` (Gemini), `MOONSHOT_API_KEY` (Kimi), `ANTHROPIC_API_KEY` (Claude), `OPENAI_API_KEY` (OpenAI), `DEEPSEEK_API_KEY` (DeepSeek), isang tumatakbong Ollama instance (`OLLAMA_BASE_URL`), AWS credentials sa pamamagitan ng standard provider chain (Bedrock - walang kailangang API key, gumagamit ng IAM), o ang `claude` CLI binary (Claude Code - walang kailangang API key, gumagamit ng iyong Claude subscription). Ang `--dedup-llm` na flag ay gumagamit ng parehong key.
- **Data residency**: ang `syag extract` ay awtomatikong tumutukoy kung aling provider ang gagamitin batay sa kung aling API key ang nakatakda (priyoridad: Gemini → Kimi → Claude → OpenAI → DeepSeek → Azure → Bedrock → Ollama). Para sa code na may mga kinakailangan sa data-residency, gamitin ang `--backend ollama` (ganap na lokal) o magpasa ng isang tahasang `--backend` na flag. Ang Kimi (`MOONSHOT_API_KEY`) ay nagruruta sa mga server ng Moonshot AI sa China.
- **Walang telemetry**, walang usage tracking, walang analytics.
- **Query logging**: bawat tawag na `syag query`, `syag path`, `syag explain`, at MCP `query_graph` ay nilo-log sa `~/.cache/syag-queries.log` sa format na JSON Lines (timestamp, tanong, corpus, mga node na ibinalik, tagal). Ang buong subgraph na mga tugon ay **hindi** iniimbak bilang default. Itakda ang `SYAG_QUERY_LOG_DISABLE=1` upang mag-opt out, o `SYAG_QUERY_LOG=/dev/null` upang patahimikin nang hindi dini-disable ang code path.

---

## Troubleshooting

Mga karaniwang isyu sa install at extraction at ang kanilang mga ayos: **[Troubleshooting](../USER_GUIDE.md)**.

---

## Buong command reference

Bawat utos at flag, na may mga halimbawa: **[CLI reference](../USER_GUIDE.md)**.

---

## Reference additions

See [the full technical reference](../REFERENCE.md) for additional labeling limits, query configuration, the latest CLI options and examples. Hosted features are outside the local release. The original translated technical material is adapted from the licensed donor; native-language review is pending. The bare install command defaults to Claude Code; select your platform explicitly. Set SYAG_BACKEND=none for deterministic code-only use, because a backend can be auto-detected. Prefer the local guide for the current tested workflow.
