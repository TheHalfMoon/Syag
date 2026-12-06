# Syag — Szybki start

Syag przekształca lokalny kod źródłowy i dokumenty w przeszukiwalny graf wiedzy dla programistów i asystentów kodowania.

## Instalacja

Zainstaluj Git i uv. Pakiet nie został jeszcze opublikowany w PyPI; użyj oficjalnego źródła.

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"
syag --help
~~~

## Analiza lokalna

W katalogu projektu ustaw backend na none. Analiza kodu nie wymaga wtedy modelu ani płatnego API.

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

## Wyszukiwanie i integracja

Zastąp nazwy funkcji nazwami ze swojego projektu i wybierz tylko potrzebną integrację. Sprawdź wyniki.

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## Więcej informacji

Do dokumentów można skonfigurować lokalną usługę Ollama. Pełny przewodnik obejmuje MCP, eksport, aktualizacje i prywatność. Witryna i usługa hostowana nie są jeszcze dostępne w tym wydaniu.

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)

---

## What it does

Co otrzymujesz od razu po instalacji:

| Capability | What you get |
|---|---|
| **Najbardziej połączone komponenty** | Koncepcje, przez które wszystko przepływa — huby grafu (zwane też *god nodes*) |
| **Podsystemy** | Graf podzielony na spójne grupy (Leiden *communities*), każda z etykietą bez użycia LLM |
| **Cross-file links** | `calls` / `imports` / `inherits` / `mixes_in` rozpoznane w około 40 językach dzięki drzewu AST tree-sitter |
| **Query, path, explain** | Zadaj pytanie, prześledź ścieżkę między dwiema rzeczami lub wyjaśnij jedną koncepcję: wszystko względem `graph.json` |
| **Rationale + doc refs** | Komentarze `# NOTE:` / `# WHY:` oraz cytowania ADR/RFC stają się pełnoprawnymi węzłami powiązanymi z kodem |
| **Beyond code** | Dokumentacja, pliki PDF, obrazy oraz pliki wideo/audio: wszystko mapuje się do tego samego grafu |
| **Local-first** | Kod jest parsowany lokalnie przez tree-sitter (bez LLM, nic nie opuszcza Twojej maszyny); tylko przebieg semantyczny po dokumentacji/mediach wywołuje backend, i to wyłącznie, jeśli go skonfigurujesz |

---

## Kiedy sięgnąć po Syag

Sięgnij po graf, gdy chcesz zrozumieć bazę kodu, a nie tylko ją przeczytać:

| Sytuacja | O co zapytać Syag |
|---|---|
| Dołączanie do nieznanego projektu | „Wyjaśnij, jak łączą się główne komponenty.” |
| Zmiana współdzielonego komponentu | „Prześledź to, co go wywołuje, i jego zależności.” |
| Badanie błędu | „Pokaż ścieżkę między tym punktem końcowym a pamięcią masową.” |
| Powrót do wcześniejszej pracy | „Znajdź odpowiednie decyzje projektowe i notatki.” |

---

## Prerequisites

| Requirement | Minimum | Check | Install |
|---|---|---|---|
| Python | 3.11.5–3.14 | `python --version` | [python.org](https://www.python.org/downloads/) |
| uv *(recommended)* | any | `uv --version` | `curl -LsSf https://astral.sh/uv/install.sh \| sh` |
| pipx *(alternative)* | any | `pipx --version` | `pip install pipx` |

**Szybka instalacja na macOS (Homebrew):**
```bash
brew install python@3.12 uv
```

**Szybka instalacja na Windows:**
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

Następnie uruchom `syag install` raz. Wykrywa, którego asystenta używasz, i rejestruje umiejętność, więc nie ma konfiguracji dla każdego asystenta z osobna. Otwórz swojego asystenta AI i wpisz `/syag .`

Aby zainstalować umiejętność asystenta w bieżącym repozytorium zamiast w profilu
użytkownika, dodaj `--project`:

```bash
syag install --project
syag install --project --platform codex
```

Instalacje w zakresie projektu zapisują pliki w bieżącym katalogu, na przykład
`.claude/skills/syag/SKILL.md` lub `.agents/skills/syag/SKILL.md` (plus
dodatkowy katalog `references/`, który umiejętność ładuje na żądanie), oraz
wypisują wskazówkę `git add` dla plików, które można zatwierdzić.
Polecenia dla poszczególnych platform, które obsługują instalacje w zakresie projektu, przyjmują tę samą flagę,
na przykład `syag claude install --project` lub `syag codex install --project`.

> [!TIP]
> Napotykasz `command not found`, problem z `pip` na Macu/Windowsie, kwestie cytowania w PowerShell, użycie `uvx`, osobliwości PATH w git-hookach lub tryb ścisły? Zobacz **[Installation](../USER_GUIDE.md)** i **[Troubleshooting](../USER_GUIDE.md)**.

<details>
<summary><b>Pick your platform</b> (20+ assistants, click to expand)</summary>

| Platform | Install command |
|----------|----------------|
| Claude Code (Linux/Mac) | `syag install` |
| Claude Code (Windows) | `syag install` (auto-detected) or `syag install --platform windows` |
| CodeBuddy | `syag install --platform codebuddy` |
| Codex | `syag install --platform codex` (wywoływany przez `$syag`) |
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
| Pi coding agent | `syag install --platform pi`, plus `syag pi guard install` dla natywnego guarda |
| Cursor | `syag cursor install` |
| Devin CLI | `syag devin install` |
| Google Antigravity | `syag antigravity install` |

Użytkownicy Codex potrzebują również `multi_agent = true` w sekcji `[features]` w pliku `~/.codex/config.toml`, aby włączyć równoległą ekstrakcję. CodeBuddy korzysta z tego samego mechanizmu narzędzia Agent i hooka PreToolUse co Claude Code. Factory Droid używa narzędzia `Task` do równoległego uruchamiania podagentów. OpenClaw i Aider korzystają z ekstrakcji sekwencyjnej (obsługa równoległych agentów jest na tych platformach wciąż we wczesnej fazie). Trae używa narzędzia Agent do równoległego uruchamiania podagentów i **nie** obsługuje hooków `PreToolUse`, więc AGENTS.md jest mechanizmem zawsze aktywnym.

`--platform agents` (alias `--platform skills`) celuje w generyczne, międzyframeworkowe lokalizacje [Agent-Skills](https://github.com/anthropics/skills): zdefiniowany w specyfikacji katalog globalny użytkownika `~/.agents/skills/` (odczytywany przez `npx skills` i frameworki zgodne ze specyfikacją) dla instalacji globalnej oraz `./.agents/skills/` dla instalacji w zakresie projektu (`--project`). Samo `syag install` z założenia pozostaje jednoplatformowe (Claude Code): użyj nazwanej platformy `agents`, gdy chcesz, aby umiejętność była wykrywalna przez dowolny framework odczytujący `.agents/skills`.

Pi nie ma hooka `PreToolUse`, więc `syag pi guard install` rejestruje natywne rozszerzenie Pi (poprzez własne `pi install <package directory>` Pi), które uruchamia zainstalowane `syag hook-guard` przed wywołaniami `read`, `grep`, `find` oraz `bash` w stylu wyszukiwania w Pi. Decyzje o świeżości/nieaktualności grafu oraz jednorazowa na sesję odmowa odczytu zindeksowanych plików przy `SYAG_HOOK_STRICT=1` pochodzą z tej samej polityki, więc Pi odpowiada zachowaniu hooków Claude Code; wskazówki docierają jako komunikat sterujący `<system-reminder source="syag">`. Wymaga Pi 0.58.4 lub nowszego: wcześniejsze wersje pozwalały, aby komunikat sterujący pominął resztę równoległej partii wywołań narzędzi. Pakiet jest dostarczany wewnątrz instalacji Syag, więc zainstaluj Syag trwale (`uv tool install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` lub `pipx install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"`, nie `uvx`), zrestartuj Pi po instalacji lub aktualizacji i usuń go za pomocą `syag pi guard uninstall`. Sprawdzane są wyłącznie lokalne cele plikowe; hook potrzebuje `syag` w bezwzględnym wpisie `PATH` poza projektem, jest ograniczony do dwusekundowego wywołania 256 KiB na wejściu / 64 KiB na wyjściu i zawodzi w sposób otwarty (fail open). Ten sam pakiet ładuje się również w [Oh My Pi](https://github.com/can1357/oh-my-pi): `omp plugin install "$(syag pi guard path)"`. Zarejestrowana ścieżka zawiera wersję Pythona i venv, więc uruchom ponownie `syag pi guard install` po zmianie którejkolwiek z nich i usuń stary wpis za pomocą `pi remove <old path>`.

> Codex używa `$syag` zamiast `/syag`.

</details>

<details>
<summary><b>Optional extras</b> (install only what you need)</summary>

| Extra | What it adds | Install |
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

## Make your assistant always use the graph

Uruchom to raz w swoim projekcie po zbudowaniu grafu:

Uruchom `syag <platform> install` raz w swoim projekcie, na przykład `syag claude install` lub `syag codex install` (albo `syag install --platform <name>`).

To zapisuje mały plik konfiguracyjny, który mówi Twojemu asystentowi, aby przy pytaniach o bazę kodu sięgał do grafu wiedzy, preferując zawężone zapytania takie jak `syag query "<question>"` zamiast czytania całego raportu lub przeszukiwania surowych plików poleceniem grep.

- **Platformy z hookami** (Claude Code, Gemini CLI): hook uruchamia się automatycznie przed wywołaniami narzędzi w stylu wyszukiwania (a w Claude Code również przed czytaniem plików źródłowych po kolei za pomocą narzędzi Read/Glob) i kieruje Twojego asystenta w stronę ścieżki grafu.
- **Platformy z plikami instrukcji** (Codex, OpenCode, Cursor itd.): trwałe pliki instrukcji (`AGENTS.md`, `.cursor/rules/` itd.) zapewniają te same wskazówki „najpierw zapytaj graf".

`GRAPH_REPORT.md` jest nadal dostępny do szerokiego przeglądu architektury.

Dokładnie to, które pliki zapisuje każda platforma (`CODEBUDDY.md` + hooki `PreToolUse` w CodeBuddy, `AGENTS.md` w Codex, natywny plugin `.kilo` w Kilo, reguła `alwaysApply` w Cursorze itd.), jest opisane w **[Always-on setup](../USER_GUIDE.md)**.

Aby usunąć syag ze wszystkich platform naraz: `syag uninstall` (dodaj `--purge`, aby usunąć również `syag-out/`). Albo użyj polecenia dla konkretnej platformy (np. `syag claude uninstall`).

### CLI skills or MCP instructions?

Instrukcje instalowane przez `syag install` oraz te dostarczane wraz z połączeniem Syag MCP opisują różne sposoby odpytywania grafu:

| Setup | Guidance to use | Query access |
|---|---|---|
| Lokalne CLI i zainstalowana umiejętność asystenta | Instrukcje platformy zapisane przez `syag install` | Uruchamiaj `syag query`, `syag path` i `syag explain` względem lokalnego grafu (domyślnie `syag-out/`). |
| Połączony serwer Syag MCP | Instrukcje połączenia i narzędzia wymienione przez ten serwer | Wywołuj wymienione narzędzia MCP względem grafu obsługiwanego przez to połączenie. Nazwy i opisy narzędzi pochodzą z serwera. |

Oba podejścia zachęcają do zawężonych zapytań do grafu przed szerokim przeszukiwaniem źródeł. Wybierz instrukcje pasujące do narzędzi, do których Twój asystent faktycznie ma dostęp; żaden z tych bloków nie ustanawia uniwersalnej reguły pierwszeństwa dla plików instrukcji Twojego asystenta. Jeśli używasz obu integracji, ustal, który graf odpytuje każda z nich, i wybierz główną ścieżkę zapytań zamiast kopiować dwa bezwarunkowe bloki instrukcji do `AGENTS.md`.

`syag install` instaluje lokalną integrację asystenta; nie ustanawia połączenia MCP. Klient MCP nie musi uruchamiać lokalnych zapytań CLI, aby korzystać z połączonego serwera. Serwer hostowany lokalnie nadal potrzebuje własnej instalacji Syag i grafu, podczas gdy hostowane połączenie może obsługiwać graf, którego nie ma w katalogu roboczym klienta. Jeśli brakuje oczekiwanych narzędzi, sprawdź odpowiednią instalację CLI lub połączenie MCP, zamiast traktować instrukcje drugiej konfiguracji jako wymienne.

---

## Podłącz swojego agenta przez MCP

Install the local MCP extra from the official source. Configure the client with the absolute path to the installed `syag-mcp` executable and `--graph /absolute/project/syag-out/graph.json`. No hosted account is required. For OpenCode 2.x, see the [release notes](https://github.com/TheHalfMoon/Syag/releases/tag/v0.1.0) and the local guide.

| Narzędzie | Co robi |
|---|---|
| `query_graph` | Zadaj pytanie w języku naturalnym i odbierz odpowiedni podgraf |
| `shortest_path` | Prześledź, jak łączą się dwa węzły |
| `get_node` / `get_neighbors` | Znajdź węzeł i to, z czym się styka |
| `get_community` / `god_nodes` | Wykryte klastry i najbardziej połączone huby |
| `get_section` | Odczytaj oznaczony obszar grafu |
| `graph_stats` | Rozmiar, języki i rozkład krawędzi grafu |

Serwer udostępnia też narzędzia do PR (`list_prs`, `get_pr_impact`, `triage_prs`), aby Twój agent mógł przeglądać pull requesty z kontekstem grafu.

---

## What's in the report

`GRAPH_REPORT.md` podsumowuje najbardziej połączone komponenty, podsystemy i kluczowe ścieżki na potrzeby szerokiego przeglądu architektury. Jak graf jest budowany i co zawiera: **[How syag works](../USER_GUIDE.md)**.

---

## What files it handles: ~40 languages

syag parsuje około 40 języków programowania lokalnie za pomocą drzewa AST tree-sitter oraz mapuje dokumentację, pliki PDF, obrazy i audio/wideo poprzez opcjonalny przebieg semantyczny. Pełna lista: **[Supported inputs](../USER_GUIDE.md)**.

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

Zobacz [pełną dokumentację poleceń](#full-command-reference) poniżej.

---

## Ignoring files

syag respektuje `.gitignore` oraz obsługuje wzorce `--exclude` i projektowy `.syagignore`. Szczegóły: **[Configuration](../USER_GUIDE.md)**.

## Project configuration

Utwórz plik `.syagrc` w katalogu głównym skanowania dla ustawień, które należą do projektu, a nie do pojedynczego uruchomienia. Jeden `key=value` w wierszu; wiersze zaczynające się od `#` są komentarzami.

**Niejednoznaczne rozszerzenia.** Niektóre rozszerzenia oznaczają różne języki w różnych projektach: `.inc` to PHP w pfSense, Pascal w drzewie Delphi, SQL lub asembler gdzie indziej; `.h` to C lub C++; `.m` to Objective-C lub MATLAB. syag musi wybrać jedno globalne ustawienie domyślne, a gdy wybierze źle, plik nie kończy się błędem: jest parsowany jako niewłaściwy język i daje garść przypadkowych węzłów, więc graf wygląda na wypełniony, podczas gdy brakuje prawdziwych symboli. Zadeklaruj, co dane rozszerzenie oznacza w Twoim repozytorium:

```
# .syagrc
# A language name:
language.inc=php
# Or an extension syag already knows:
language.tpl=.ts
# Baked into the git hooks (see Team setup):
viz_node_limit=0
```

Deklaracja przepływa przez klasyfikację, wybór ekstraktora, gramatykę i rozpoznawanie, importy, `syag watch` oraz pamięć podręczną AST (plik ponownie sparsowany pod innym językiem nigdy nie używa ponownie starego wpisu), a ten sam `.syagrc` jest odczytywany przez `extract`, `update`, hooki, serwer MCP oraz umiejętność `/syag`. Literówka jest raz zgłaszana na stderr, a skanowanie jest kontynuowane z ustawieniami domyślnymi. Jak deklaracje współdziałają z buforowaniem, przyrostowymi przebudowami i rozpoznawaniem importów: **[Configuration](../USER_GUIDE.md)**.

---

## Team setup

Zatwierdź lub udostępnij graf, aby cały Twój zespół odpytywał ten sam kontekst, i przeglądaj pull requesty z kontekstem grafu. Zobacz **[Share context with your team](../USER_GUIDE.md)** i **[Review pull requests](../USER_GUIDE.md)**.

---

## Using the graph directly

Poza Twoim asystentem AI możesz odpytywać `graph.json` bezpośrednio z CLI za pomocą `syag query`, `syag path` i `syag explain`. Nazwa pasująca do kilku węzłów jest odrzucana z wypisaniem kandydatów, zamiast być zgadywana. Skrypty mogą odczytać wynik z kodu wyjścia: `0` odpowiedź, `3` niejednoznaczna nazwa, `4` brak pasującego węzła. Zobacz **[Ask better graph questions](../USER_GUIDE.md)** oraz **[query reference](../USER_GUIDE.md)**.

---

## Environment variables

Backendy, klucze API, zachowanie hooków i strojenie są kontrolowane przez zmienne środowiskowe. Pełna tabela: **[Configuration](../USER_GUIDE.md)**.

---

## Privacy

- **Pliki kodu**: przetwarzane lokalnie przez tree-sitter. Nic nie opuszcza Twojej maszyny. Korpus zawierający wyłącznie kod nie wymaga klucza API: `syag extract` działa w pełni offline. W mieszanym repozytorium dodaj `--code-only`, aby zindeksować tylko kod i pominąć dokumentację/pliki PDF/obrazy, które w przeciwnym razie wymagałyby LLM.
- **Wideo / audio**: transkrybowane lokalnie za pomocą faster-whisper. Nic nie opuszcza Twojej maszyny.
- **Dokumentacja, pliki PDF, obrazy**: wysyłane do Twojego asystenta AI w celu ekstrakcji semantycznej (poprzez umiejętność `/syag`, z użyciem dowolnego modelu, na którym działa Twoja sesja IDE). Bezgłowe `syag extract` wymaga `GEMINI_API_KEY` / `GOOGLE_API_KEY` (Gemini), `MOONSHOT_API_KEY` (Kimi), `ANTHROPIC_API_KEY` (Claude), `OPENAI_API_KEY` (OpenAI), `DEEPSEEK_API_KEY` (DeepSeek), działającej instancji Ollama (`OLLAMA_BASE_URL`), poświadczeń AWS poprzez standardowy łańcuch dostawców (Bedrock: nie jest potrzebny klucz API, używa IAM) lub binarki CLI `claude` (Claude Code: nie jest potrzebny klucz API, używa Twojej subskrypcji Claude). Flaga `--dedup-llm` używa tego samego klucza.
- **Rezydencja danych**: `syag extract` automatycznie wykrywa, którego dostawcy użyć, na podstawie tego, który klucz API jest ustawiony (priorytet: Gemini → Kimi → Claude → OpenAI → DeepSeek → Azure → Bedrock → Ollama). W przypadku kodu z wymaganiami dotyczącymi rezydencji danych użyj `--backend ollama` (w pełni lokalnie) lub przekaż jawną flagę `--backend`. Kimi (`MOONSHOT_API_KEY`) kieruje do serwerów Moonshot AI w Chinach.
- **Brak telemetrii**, brak śledzenia użycia, brak analityki.
- **Rejestrowanie zapytań**: każde wywołanie `syag query`, `syag path`, `syag explain` oraz MCP `query_graph` jest zapisywane do `~/.cache/syag-queries.log` w formacie JSON Lines (znacznik czasu, pytanie, korpus, liczba zwróconych węzłów, czas trwania). Pełne odpowiedzi podgrafu **nie** są domyślnie przechowywane. Ustaw `SYAG_QUERY_LOG_DISABLE=1`, aby zrezygnować, lub `SYAG_QUERY_LOG=/dev/null`, aby wyciszyć bez wyłączania ścieżki kodu.

---

## Troubleshooting

Typowe problemy z instalacją i ekstrakcją oraz ich rozwiązania: **[Troubleshooting](../USER_GUIDE.md)**.

---

## Full command reference

Każde polecenie i flaga, z przykładami: **[CLI reference](../USER_GUIDE.md)**.

---

## Reference additions

See [the full technical reference](../REFERENCE.md) for additional labeling limits, query configuration, the latest CLI options and examples. Hosted features are outside the local release. The original translated technical material is adapted from the licensed donor; native-language review is pending. The bare install command defaults to Claude Code; select your platform explicitly. Set SYAG_BACKEND=none for deterministic code-only use, because a backend can be auto-detected. Prefer the local guide for the current tested workflow.
