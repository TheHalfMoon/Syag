# Syag — Rychlý start

Syag vytváří z místního zdrojového kódu a dokumentů prohledávatelný znalostní graf pro vývojáře a programovací asistenty.

## Instalace

Nainstalujte Git a uv. Balíček zatím není publikován na PyPI; použijte oficiální zdroj.

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"
syag --help
~~~

## Místní analýza

V adresáři projektu nastavte backend na none. Analýza kódu pak nevyžaduje model ani placené API.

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

## Vyhledávání a integrace

Nahraďte názvy funkcí skutečnými názvy v projektu a vyberte pouze potřebnou integraci. Ověřte výsledky před použitím.

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## Další informace

Pro dokumenty lze nakonfigurovat místní Ollama. Podrobný návod popisuje MCP, export, aktualizace a ochranu soukromí. Web a hostovaná služba zatím nejsou součástí vydání.

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)

---

## Co to dělá

Co dostanete rovnou z krabice:

| Schopnost | Co získáte |
|---|---|
| **Nejvíce propojené komponenty** | Koncepty, kterými vše protéká — huby grafu (také nazývané *god nodes*) |
| **Podsystémy** | Graf rozdělený do soudržných skupin (Leiden *communities*), každá s popiskem bez LLM |
| **Propojení napříč soubory** | `calls` / `imports` / `inherits` / `mixes_in` rozlišené napříč ~40 jazyky pomocí tree-sitter AST |
| **Query, path, explain** | Položte otázku, vysledujte cestu mezi dvěma věcmi nebo vysvětlete jeden koncept, vše proti `graph.json` |
| **Zdůvodnění + odkazy na dokumentaci** | Komentáře `# NOTE:` / `# WHY:` a citace ADR/RFC se stávají prvotřídními uzly propojenými s kódem |
| **Nad rámec kódu** | Dokumentace, PDF, obrázky a video/audio se vše mapuje do stejného grafu |
| **Lokální na prvním místě** | Kód se parsuje lokálně pomocí tree-sitter (bez LLM, nic neopouští váš počítač); pouze sémantický průchod přes dokumentaci/média volá backend, a to jen pokud nějaký nakonfigurujete |

---

## Kdy sáhnout po Syag

Sáhněte po grafu, když potřebujete porozumět kódové základně, ne ji jen pročíst:

| Situace | Na co se zeptat Syag |
|---|---|
| Zapojení do neznámého projektu | „Vysvětlete, jak se propojují hlavní komponenty.“ |
| Změna sdílené komponenty | „Vysledujte její volající a závislosti.“ |
| Zkoumání chyby | „Ukažte cestu mezi tímto koncovým bodem a úložištěm.“ |
| Návrat k dřívější práci | „Najděte relevantní návrhová rozhodnutí a poznámky.“ |

---

## Předpoklady

| Požadavek | Minimum | Kontrola | Instalace |
|---|---|---|---|
| Python | 3.11.5–3.14 | `python --version` | [python.org](https://www.python.org/downloads/) |
| uv *(doporučeno)* | jakékoli | `uv --version` | `curl -LsSf https://astral.sh/uv/install.sh \| sh` |
| pipx *(alternativa)* | jakékoli | `pipx --version` | `pip install pipx` |

**Rychlá instalace na macOS (Homebrew):**
```bash
brew install python@3.12 uv
```

**Rychlá instalace na Windows:**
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

Poté jednou spusťte `syag install`. Detekuje, kterého asistenta používáte, a zaregistruje skill, takže není nutná žádná konfigurace pro jednotlivé asistenty. Otevřete svého AI asistenta a napište `/syag .`

Chcete-li nainstalovat asistentský skill do aktuálního repozitáře namísto vašeho uživatelského
profilu, přidejte `--project`:

```bash
syag install --project
syag install --project --platform codex
```

Instalace omezené na projekt zapisují do aktuálního adresáře, například
`.claude/skills/syag/SKILL.md` nebo `.agents/skills/syag/SKILL.md` (plus
sidecar `references/`, který skill načítá na vyžádání), a
vypíší nápovědu `git add` pro soubory, které lze commitnout.
Příkazy pro jednotlivé platformy, které podporují instalace omezené na projekt, přijímají stejný přepínač,
například `syag claude install --project` nebo `syag codex install --project`.

> [!TIP]
> Narážíte na `command not found`, problém s `pip` na Macu/Windows, uvozovkování v PowerShellu, použití `uvx`, zvláštnosti PATH u git hooků nebo strict mode? Viz **[Instalace](../USER_GUIDE.md)** a **[Řešení potíží](../USER_GUIDE.md)**.

<details>
<summary><b>Vyberte svou platformu</b> (20+ asistentů, klikněte pro rozbalení)</summary>

| Platforma | Instalační příkaz |
|----------|----------------|
| Claude Code (Linux/Mac) | `syag install` |
| Claude Code (Windows) | `syag install` (automaticky detekováno) nebo `syag install --platform windows` |
| CodeBuddy | `syag install --platform codebuddy` |
| Codex | `syag install --platform codex` (vyvolává se přes `$syag`) |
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
| Agent Skills (napříč frameworky) | `syag install --platform agents` (alias `--platform skills`) |
| Kiro IDE/CLI | `syag kiro install` |
| Pi coding agent | `syag install --platform pi`, plus `syag pi guard install` pro nativní guard |
| Cursor | `syag cursor install` |
| Devin CLI | `syag devin install` |
| Google Antigravity | `syag antigravity install` |

Uživatelé Codexu také potřebují `multi_agent = true` pod `[features]` v `~/.codex/config.toml` pro paralelní extrakci. CodeBuddy používá stejný mechanismus Agent tool a PreToolUse hook jako Claude Code. Factory Droid používá nástroj `Task` pro paralelní rozesílání subagentů. OpenClaw a Aider používají sekvenční extrakci (podpora paralelních agentů je na těchto platformách stále v rané fázi). Trae používá nástroj Agent pro paralelní rozesílání subagentů a **ne**podporuje hooky `PreToolUse`, takže AGENTS.md je vždy zapnutý mechanismus.

`--platform agents` (alias `--platform skills`) cílí na generické umístění [Agent-Skills](https://github.com/anthropics/skills) napříč frameworky: specifikací definované uživatelsky globální `~/.agents/skills/` (čtené pomocí `npx skills` a frameworky kompatibilními se specifikací) pro globální instalaci a `./.agents/skills/` pro projektovou (`--project`) instalaci. Holé `syag install` zůstává záměrně pro jedinou platformu (Claude Code): pojmenovanou platformu `agents` použijte tehdy, když chcete, aby byl skill zjistitelný jakýmkoli frameworkem, který čte `.agents/skills`.

Pi nemá hook `PreToolUse`, takže `syag pi guard install` registruje nativní rozšíření Pi (prostřednictvím vlastního `pi install <package directory>` od Pi), které spouští nainstalovaný `syag hook-guard` před voláními `read`, `grep`, `find` a vyhledávacími `bash` voláními Pi. Rozhodnutí o čerstvém/zastaralém grafu a jednou-za-relaci odepření indexovaného čtení pomocí `SYAG_HOOK_STRICT=1` pocházejí ze stejné politiky, takže Pi odpovídá chování hooku Claude Code; navádění přichází jako steering zpráva `<system-reminder source="syag">`. Vyžaduje Pi 0.58.4 nebo novější: starší verze nechaly steering zprávu přeskočit zbytek dávky paralelních volání nástrojů. Balíček se dodává uvnitř instalace Syag, takže nainstalujte Syag trvale (`uv tool install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` nebo `pipx install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"`, nikoli `uvx`), po instalaci nebo upgradu restartujte Pi a odeberte jej pomocí `syag pi guard uninstall`. Kontrolují se pouze lokální souborové cíle; hook potřebuje `syag` na absolutní položce `PATH` mimo projekt, je omezen na dvousekundové volání s 256 KiB vstupu / 64 KiB výstupu a selhává bezpečně (fail open). Stejný balíček se také načítá v [Oh My Pi](https://github.com/can1357/oh-my-pi): `omp plugin install "$(syag pi guard path)"`. Registrovaná cesta obsahuje verzi Pythonu a venv, takže po změně kterékoli z nich znovu spusťte `syag pi guard install` a starou položku odeberte pomocí `pi remove <old path>`.

> Codex používá `$syag` namísto `/syag`.

</details>

<details>
<summary><b>Volitelná rozšíření</b> (nainstalujte jen to, co potřebujete)</summary>

| Rozšíření | Co přidává | Instalace |
|---|---|---|
| `pdf` | Extrakce PDF | `uv tool install "syag[pdf] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `office` | Podpora `.docx` a `.xlsx` | `uv tool install "syag[office] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `google` | Vykreslování Google Sheets | `uv tool install "syag[google] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `video` | Transkripce videa/audia (faster-whisper + yt-dlp) | `uv tool install "syag[video] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `mcp` | MCP stdio server | `uv tool install "syag[mcp] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `neo4j` | Podpora pushe do Neo4j | `uv tool install "syag[neo4j] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `falkordb` | Podpora pushe do FalkorDB | `uv tool install "syag[falkordb] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `svg` | Export grafu do SVG | `uv tool install "syag[svg] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `leiden` | Detekce komunit Leiden (graspologic na Pythonu < 3.13; nativní backend na 3.13+) | `uv tool install "syag[leiden] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `ollama` | Lokální inference Ollama | `uv tool install "syag[ollama] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `openai` | OpenAI / API kompatibilní s OpenAI | `uv tool install "syag[openai] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `gemini` | Google Gemini API | `uv tool install "syag[gemini] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `anthropic` | Anthropic Claude API (`--backend claude`, používá `ANTHROPIC_API_KEY`) | `uv tool install "syag[anthropic] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `bedrock` | AWS Bedrock (používá IAM, bez API klíče) | `uv tool install "syag[bedrock] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `azure` | Azure OpenAI Service (`--backend azure`, používá `AZURE_OPENAI_API_KEY` + `AZURE_OPENAI_ENDPOINT`) | `uv tool install "syag[openai] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `sql` | Extrakce SQL schématu | `uv tool install "syag[sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `postgres` | Živá introspekce PostgreSQL (`--postgres DSN`) | `uv tool install "syag[postgres] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `dm` | Extrakce AST pro BYOND DreamMaker `.dm`/`.dme` (může vyžadovat C kompilátor + `python3-dev`, pokud žádný wheel neodpovídá vaší platformě) | `uv tool install "syag[dm] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `terraform` | Extrakce AST pro Terraform / HCL `.tf`/`.tfvars`/`.hcl` | `uv tool install "syag[terraform] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `pascal` | Extrakce AST pro Pascal / Delphi `.pas`/`.dpr`/`.dpk`/`.inc` (přesnější hrany `calls`/`inherits`; při nepřítomnosti se vrací k regexovému extraktoru) | `uv tool install "syag[pascal] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `ocaml` | Extrakce AST pro OCaml `.ml`/`.mli` | `uv tool install "syag[ocaml] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `commonlisp` | Extrakce AST pro Common Lisp `.lisp`/`.cl`/`.lsp`/`.asd` | `uv tool install "syag[commonlisp] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `robot` | Extrakce Robot Framework `.robot`/`.resource` (suity, testovací případy, klíčová slova, hrany volání klíčových slov a importů resource/library) | `uv tool install "syag[robot] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `chinese` | Segmentace čínských dotazů (jieba) | `uv tool install "syag[chinese] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `all` | Vše výše uvedené | `uv tool install "syag[all] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |

</details>

---

## Přimějte svého asistenta vždy používat graf

Spusťte toto jednou ve svém projektu po sestavení grafu:

Spusťte `syag <platform> install` jednou ve svém projektu, například `syag claude install` nebo `syag codex install` (nebo `syag install --platform <name>`).

Toto zapíše malý konfigurační soubor, který řekne vašemu asistentovi, aby u otázek o kódové bázi konzultoval znalostní graf a dával přednost omezeným dotazům jako `syag query "<question>"` před čtením celého reportu nebo grepováním surových souborů.

- **Platformy s hooky** (Claude Code, Gemini CLI): hook se spustí automaticky před voláními nástrojů vyhledávacího typu (a na Claude Code před čtením zdrojových souborů jeden po druhém pomocí nástrojů Read/Glob) a nasměruje vašeho asistenta k cestě přes graf.
- **Platformy s instrukčními soubory** (Codex, OpenCode, Cursor atd.): trvalé instrukční soubory (`AGENTS.md`, `.cursor/rules/` atd.) poskytují stejné navádění s předností dotazu.

`GRAPH_REPORT.md` je stále k dispozici pro širokou architektonickou revizi.

Přesně které soubory každá platforma zapisuje (CodeBuddy `CODEBUDDY.md` + hooky `PreToolUse`, Codex `AGENTS.md`, nativní plugin `.kilo` u Kilo, pravidlo `alwaysApply` u Cursoru a tak dále) je pokryto v **[Nastavení vždy zapnuto](../USER_GUIDE.md)**.

Chcete-li odebrat syag ze všech platforem najednou: `syag uninstall` (přidejte `--purge`, chcete-li také smazat `syag-out/`). Nebo použijte příkaz pro jednotlivou platformu (např. `syag claude uninstall`).

### CLI skills nebo MCP instrukce?

Instrukce instalované pomocí `syag install` a ty dodávané s připojením Syag MCP popisují různé způsoby, jak dotazovat graf:

| Nastavení | Pokyny k použití | Přístup k dotazům |
|---|---|---|
| Lokální CLI a nainstalovaný asistentský skill | Instrukce platformy zapsané pomocí `syag install` | Spusťte `syag query`, `syag path` a `syag explain` proti lokálnímu grafu (ve výchozím nastavení `syag-out/`). |
| Připojený Syag MCP server | Instrukce připojení a nástroje uvedené tímto serverem | Volejte uvedené MCP nástroje proti grafu obsluhovanému tímto připojením. Názvy a popisy nástrojů pocházejí ze serveru. |

Obojí podporuje omezené dotazy do grafu před širokým vyhledáváním ve zdroji. Vyberte instrukce, které odpovídají nástrojům, k nimž má váš asistent skutečně přístup; žádný z bloků nestanovuje univerzální pravidlo přednosti pro instrukční soubory vašeho asistenta. Pokud používáte obě integrace, zjistěte, který graf každá z nich dotazuje, a vyberte primární cestu dotazů namísto kopírování dvou nepodmíněných instrukčních bloků do `AGENTS.md`.

`syag install` instaluje lokální asistentskou integraci; nenavazuje MCP připojení. MCP klient nepotřebuje spouštět lokální CLI dotazy, aby mohl používat svůj připojený server. Lokálně hostovaný server stále potřebuje vlastní instalaci Syag a graf, zatímco hostované připojení může obsluhovat graf, který není přítomen v pracovním adresáři klienta. Pokud očekávané nástroje chybí, zkontrolujte příslušnou instalaci CLI nebo MCP připojení, místo abyste instrukce druhého nastavení považovali za zaměnitelné.

---

## Připojte svého agenta přes MCP

Install the local MCP extra from the official source. Configure the client with the absolute path to the installed `syag-mcp` executable and `--graph /absolute/project/syag-out/graph.json`. No hosted account is required. For OpenCode 2.x, see the [release notes](https://github.com/TheHalfMoon/Syag/releases/tag/v0.1.0) and the local guide.

| Nástroj | Co dělá |
|---|---|
| `query_graph` | Položte otázku v běžném jazyce a získejte relevantní podgraf |
| `shortest_path` | Vysledujte, jak se dva uzly propojují |
| `get_node` / `get_neighbors` | Vyhledejte uzel a to, čeho se dotýká |
| `get_community` / `god_nodes` | Detekované klastry a nejvíce propojené huby |
| `get_section` | Přečtěte si označenou oblast grafu |
| `graph_stats` | Velikost, jazyky a rozpis hran grafu |

Server také zpřístupňuje nástroje pro PR (`list_prs`, `get_pr_impact`, `triage_prs`), takže váš agent může revidovat pull requesty s kontextem grafu.

---

## Co je v reportu

`GRAPH_REPORT.md` shrnuje nejvíce propojené komponenty, podsystémy a klíčové cesty pro širokou architektonickou revizi. Jak se graf sestavuje a co obsahuje: **[Jak syag funguje](../USER_GUIDE.md)**.

---

## Jaké soubory zpracovává: ~40 languages

syag parsuje ~40 programovacích jazyků lokálně pomocí tree-sitter AST a mapuje dokumentaci, PDF, obrázky a audio/video prostřednictvím volitelného sémantického průchodu. Úplný seznam: **[Podporované vstupy](../USER_GUIDE.md)**.

---

## Běžné příkazy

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

Viz [úplná reference příkazů](#full-command-reference) níže.

---

## Ignorování souborů

syag respektuje `.gitignore` a podporuje vzory `--exclude` a projektový `.syagignore`. Podrobnosti: **[Konfigurace](../USER_GUIDE.md)**.

## Konfigurace projektu

Vytvořte `.syagrc` v kořeni skenování pro nastavení, která patří projektu spíše než jednomu běhu. Jeden `key=value` na řádek; řádky začínající `#` jsou komentáře.

**Nejednoznačné přípony.** Některé přípony znamenají v různých projektech různé jazyky: `.inc` je PHP na pfSense, Pascal ve stromu Delphi, SQL nebo assembler jinde; `.h` je C nebo C++; `.m` je Objective-C nebo MATLAB. syag musí zvolit jeden globální výchozí jazyk, a když zvolí špatně, soubor neselže: parsuje se jako špatný jazyk a vrací hrstku náhodných uzlů, takže graf vypadá zaplněný, zatímco skutečné symboly chybí. Deklarujte, co přípona ve vašem repozitáři znamená:

```
# .syagrc
# A language name:
language.inc=php
# Or an extension syag already knows:
language.tpl=.ts
# Baked into the git hooks (see Team setup):
viz_node_limit=0
```

Deklarace prochází klasifikací, výběrem extraktoru, gramatikou a rozlišením, importy, `syag watch` a AST cache (soubor znovu parsovaný pod jiným jazykem nikdy nepoužije starou položku) a stejný `.syagrc` čtou `extract`, `update`, hooky, MCP server a skill `/syag`. Překlep je jednou nahlášen na stderr a sken pokračuje s výchozími hodnotami. Jak deklarace interagují s cachováním, inkrementálními rebuildy a rozlišením importů: **[Konfigurace](../USER_GUIDE.md)**.

---

## Týmové nastavení

Commitněte nebo sdílejte graf, aby celý váš tým dotazoval stejný kontext, a revidujte pull requesty s kontextem grafu. Viz **[Sdílejte kontext se svým týmem](../USER_GUIDE.md)** a **[Revidujte pull requesty](../USER_GUIDE.md)**.

---

## Používání grafu přímo

Kromě vašeho AI asistenta dotazujte `graph.json` přímo z CLI pomocí `syag query`, `syag path` a `syag explain`. Název, který odpovídá více uzlům, je odmítnut s uvedenými kandidáty, místo aby byl uhodnut. Skripty mohou číst výsledek z návratového kódu: `0` odpověď, `3` nejednoznačný název, `4` žádný odpovídající uzel. Viz **[Pokládejte lepší otázky grafu](../USER_GUIDE.md)** a **[reference dotazů](../USER_GUIDE.md)**.

---

## Proměnné prostředí

Backendy, API klíče, chování hooků a ladění se řídí proměnnými prostředí. Úplná tabulka: **[Konfigurace](../USER_GUIDE.md)**.

---

## Soukromí

- **Soubory s kódem**: zpracovány lokálně pomocí tree-sitter. Nic neopouští váš počítač. Korpus obsahující pouze kód nevyžaduje žádný API klíč: `syag extract` běží plně offline. U smíšeného repozitáře přidejte `--code-only`, chcete-li indexovat jen kód a přeskočit dokumentaci/PDF/obrázky, které by jinak potřebovaly LLM.
- **Video / audio**: transkribováno lokálně pomocí faster-whisper. Nic neopouští váš počítač.
- **Dokumentace, PDF, obrázky**: odeslány vašemu AI asistentovi pro sémantickou extrakci (prostřednictvím skillu `/syag`, s použitím jakéhokoli modelu, který běží ve vaší relaci IDE). Headless `syag extract` vyžaduje `GEMINI_API_KEY` / `GOOGLE_API_KEY` (Gemini), `MOONSHOT_API_KEY` (Kimi), `ANTHROPIC_API_KEY` (Claude), `OPENAI_API_KEY` (OpenAI), `DEEPSEEK_API_KEY` (DeepSeek), běžící instanci Ollama (`OLLAMA_BASE_URL`), přihlašovací údaje AWS přes standardní řetězec poskytovatelů (Bedrock - není potřeba API klíč, používá IAM) nebo binárku CLI `claude` (Claude Code - není potřeba API klíč, používá vaše předplatné Claude). Přepínač `--dedup-llm` používá stejný klíč.
- **Rezidence dat**: `syag extract` automaticky detekuje, kterého poskytovatele použít, podle toho, který API klíč je nastaven (priorita: Gemini → Kimi → Claude → OpenAI → DeepSeek → Azure → Bedrock → Ollama). U kódu s požadavky na rezidenci dat použijte `--backend ollama` (plně lokální) nebo předejte explicitní přepínač `--backend`. Kimi (`MOONSHOT_API_KEY`) směruje na servery Moonshot AI v Číně.
- **Žádná telemetrie**, žádné sledování využití, žádná analytika.
- **Logování dotazů**: každé volání `syag query`, `syag path`, `syag explain` a MCP `query_graph` je logováno do `~/.cache/syag-queries.log` ve formátu JSON Lines (časová značka, otázka, korpus, vrácené uzly, doba trvání). Úplné odpovědi podgrafu ve výchozím nastavení **ne**jsou ukládány. Nastavte `SYAG_QUERY_LOG_DISABLE=1` pro opt-out nebo `SYAG_QUERY_LOG=/dev/null` pro ztišení bez vypnutí kódové cesty.

---

## Řešení potíží

Běžné problémy s instalací a extrakcí a jejich řešení: **[Řešení potíží](../USER_GUIDE.md)**.

---

## Úplná reference příkazů

Každý příkaz a přepínač, s příklady: **[CLI reference](../USER_GUIDE.md)**.

---

## Reference additions

See [the full technical reference](../REFERENCE.md) for additional labeling limits, query configuration, the latest CLI options and examples. Hosted features are outside the local release. The original translated technical material is adapted from the licensed donor; native-language review is pending. The bare install command defaults to Claude Code; select your platform explicitly. Set SYAG_BACKEND=none for deterministic code-only use, because a backend can be auto-detected. Prefer the local guide for the current tested workflow.
