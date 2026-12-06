# Syag — Pikaopas

Syag muuntaa paikallisen lähdekoodin ja asiakirjat haettavaksi tietämysgraafiksi kehittäjille ja koodausavustajille.

## Asennus

Asenna Git ja uv. Pakettia ei ole vielä julkaistu PyPI:ssä; käytä virallista lähdettä.

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"
syag --help
~~~

## Paikallinen analyysi

Aseta projektihakemistossa backend-arvoksi none. Koodin analyysi ei tällöin tarvitse mallia tai maksullista APIa.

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

## Haku ja integraatio

Korvaa funktioiden nimet projektisi nimillä ja valitse vain tarvittava integraatio. Tarkista tulokset.

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## Lisätietoja

Asiakirjoille voi määrittää paikallisen Ollaman. Koko opas käsittelee MCP:tä, vientiä, päivityksiä ja yksityisyyttä. Verkkosivusto ja isännöity palvelu eivät vielä kuulu julkaisuun.

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)

---

## Mitä se tekee

Mitä saat suoraan laatikosta:

| Ominaisuus | Mitä saat |
|---|---|
| **Eniten yhteyksiä omaavat komponentit** | Käsitteet, joiden läpi kaikki virtaa — graafin keskittymät (kutsutaan myös *god nodes*) |
| **Alijärjestelmät** | Graafi jaettuna yhtenäisiin ryhmiin (Leiden *yhteisöt*), kukin LLM-vapaalla etiketillä |
| **Tiedostojen väliset linkit** | `calls` / `imports` / `inherits` / `mixes_in` ratkaistuna ~40 kielen yli tree-sitter AST:llä |
| **Query, path, explain** | Esitä kysymys, jäljitä polku kahden asian välillä tai selitä yksi käsite, kaikki `graph.json`-tiedostoa vasten |
| **Perustelut + dokumenttiviittaukset** | `# NOTE:` / `# WHY:` -kommentit ja ADR/RFC-viittaukset muuttuvat ensiluokkaisiksi solmuiksi, jotka on linkitetty koodiin |
| **Koodin yli** | Dokumentit, PDF-tiedostot, kuvat ja video/ääni kartoittuvat kaikki samaan graafiin |
| **Paikallinen ensin** | Koodi jäsennetään paikallisesti tree-sitterillä (ei LLM:ää, mikään ei poistu koneeltasi); vain dokumenttien/median semanttinen käsittely kutsuu taustajärjestelmää, ja vain jos määrität sellaisen |

---

## Milloin kannattaa turvautua Syagyn

Turvaudu graafiin, kun sinun pitää ymmärtää koodikanta, et vain lukea sitä läpi:

| Tilanne | Mitä kysyä Syagltä |
|---|---|
| Tuntemattomaan projektiin liittyminen | "Selitä, miten pääkomponentit liittyvät toisiinsa." |
| Jaetun komponentin muuttaminen | "Jäljitä sen kutsujat ja riippuvuudet." |
| Bugin tutkiminen | "Näytä polku tämän päätepisteen ja tallennuksen välillä." |
| Aiempaan työhön palaaminen | "Etsi olennaiset suunnittelupäätökset ja muistiinpanot." |

---

## Edellytykset

| Vaatimus | Vähimmäis | Tarkista | Asenna |
|---|---|---|---|
| Python | 3.11.5–3.14 | `python --version` | [python.org](https://www.python.org/downloads/) |
| uv *(suositeltu)* | mikä tahansa | `uv --version` | `curl -LsSf https://astral.sh/uv/install.sh \| sh` |
| pipx *(vaihtoehto)* | mikä tahansa | `pipx --version` | `pip install pipx` |

**macOS pika-asennus (Homebrew):**
```bash
brew install python@3.12 uv
```

**Windows pika-asennus:**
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

Aja sitten `syag install` kerran. Se tunnistaa, mitä avustajaa ajat, ja rekisteröi taidon, joten avustajakohtaista asetusta ei tarvita. Avaa AI-avustajasi ja kirjoita `/syag .`

Asentaaksesi avustajataidon nykyiseen repositorioon käyttäjäprofiilisi sijaan,
lisää `--project`:

```bash
syag install --project
syag install --project --platform codex
```

Projektikohtaiset asennukset kirjoittuvat nykyisen hakemiston alle, esimerkiksi
`.claude/skills/syag/SKILL.md` tai `.agents/skills/syag/SKILL.md` (sekä
`references/`-sivutiedosto, jonka taito lataa tarvittaessa), ja
tulostavat `git add` -vihjeen tiedostoille, jotka voidaan committaa.
Alustakohtaiset komennot, jotka tukevat projektikohtaisia asennuksia, hyväksyvät saman lipun,
esimerkiksi `syag claude install --project` tai `syag codex install --project`.

> [!TIP]
> Törmäätkö `command not found`-virheeseen, `pip`-ongelmaan Macilla/Windowsilla, PowerShell-lainausmerkkeihin, `uvx`-käyttöön, git-hookien PATH-erikoisuuksiin tai strict-tilaan? Katso **[Asennus](../USER_GUIDE.md)** ja **[Vianetsintä](../USER_GUIDE.md)**.

<details>
<summary><b>Valitse alustasi</b> (20+ avustajaa, laajenna klikkaamalla)</summary>

| Alusta | Asennuskomento |
|----------|----------------|
| Claude Code (Linux/Mac) | `syag install` |
| Claude Code (Windows) | `syag install` (tunnistetaan automaattisesti) tai `syag install --platform windows` |
| CodeBuddy | `syag install --platform codebuddy` |
| Codex | `syag install --platform codex` (kutsu komennolla `$syag`) |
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
| Agent Skills (kehysten välinen) | `syag install --platform agents` (alias `--platform skills`) |
| Kiro IDE/CLI | `syag kiro install` |
| Pi coding agent | `syag install --platform pi`, sekä `syag pi guard install` natiivia vartijaa varten |
| Cursor | `syag cursor install` |
| Devin CLI | `syag devin install` |
| Google Antigravity | `syag antigravity install` |

Codex-käyttäjät tarvitsevat myös `multi_agent = true` kohdan `[features]` alle tiedostossa `~/.codex/config.toml` rinnakkaista ekstraktiota varten. CodeBuddy käyttää samaa Agent-työkalua ja PreToolUse-hookmekanismia kuin Claude Code. Factory Droid käyttää `Task`-työkalua rinnakkaiseen aliagenttien lähetykseen. OpenClaw ja Aider käyttävät peräkkäistä ekstraktiota (rinnakkaisten agenttien tuki on vielä varhaisessa vaiheessa näillä alustoilla). Trae käyttää Agent-työkalua rinnakkaiseen aliagenttien lähetykseen eikä tue `PreToolUse`-hookeja, joten AGENTS.md on aina päällä oleva mekanismi.

`--platform agents` (alias `--platform skills`) kohdistuu geneerisiin kehysten välisiin [Agent-Skills](https://github.com/anthropics/skills)-sijainteihin: spesifikaation käyttäjäglobaali `~/.agents/skills/` (jonka lukevat `npx skills` ja spesifikaation mukaiset kehykset) globaaliin asennukseen, ja `./.agents/skills/` projektiasennukseen (`--project`). Pelkkä `syag install` pysyy yksialustaisena (Claude Code) tarkoituksella: käytä nimettyä `agents`-alustaa, kun haluat taidon olevan minkä tahansa `.agents/skills`-polun lukevan kehyksen löydettävissä.

Pillä ei ole `PreToolUse`-hookia, joten `syag pi guard install` rekisteröi natiivin Pi-laajennuksen (Pin oman `pi install <package directory>` -komennon kautta), joka ajaa asennetun `syag hook-guard` -komennon ennen Pin `read`-, `grep`-, `find`- ja hakutyylisiä `bash`-kutsuja. Tuore/vanhentunut graafipäätös ja `SYAG_HOOK_STRICT=1`-asetuksen kerran per istunto tapahtuva indeksoidun luvun esto tulevat samasta käytännöstä, joten Pi vastaa Claude Coden hook-käyttäytymistä; ohjaus saapuu `<system-reminder source="syag">`-ohjausviestinä. Se tarvitsee Pi 0.58.4:n tai uudemman: aiemmat versiot antavat ohjausviestin ohittaa loput rinnakkaisesta työkalukutsuerästä. Paketti toimitetaan Syag-asennuksen sisällä, joten asenna Syag pysyvästi (`uv tool install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` tai `pipx install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"`, ei `uvx`), käynnistä Pi uudelleen asennuksen tai päivityksen jälkeen, ja poista se komennolla `syag pi guard uninstall`. Vain paikalliset tiedostokohteet tarkastetaan; hook tarvitsee `syag`-komennon absoluuttisessa `PATH`-merkinnässä projektin ulkopuolella, on rajattu kahden sekunnin, 256 KiB sisään / 64 KiB ulos -kutsuun, ja epäonnistuu avoimesti. Sama paketti latautuu myös [Oh My Pi](https://github.com/can1357/oh-my-pi)-ympäristössä: `omp plugin install "$(syag pi guard path)"`. Rekisteröity polku sisältää Python-version ja venvin, joten aja `syag pi guard install` uudelleen jommankumman muuttamisen jälkeen, ja poista vanha merkintä komennolla `pi remove <old path>`.

> Codex käyttää `$syag` komennon `/syag` sijaan.

</details>

<details>
<summary><b>Valinnaiset lisäosat</b> (asenna vain se, mitä tarvitset)</summary>

| Lisäosa | Mitä se lisää | Asenna |
|---|---|---|
| `pdf` | PDF-ekstraktio | `uv tool install "syag[pdf] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `office` | `.docx`- ja `.xlsx`-tuki | `uv tool install "syag[office] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `google` | Google Sheetsin renderöinti | `uv tool install "syag[google] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `video` | Videon/äänen litterointi (faster-whisper + yt-dlp) | `uv tool install "syag[video] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `mcp` | MCP stdio-palvelin | `uv tool install "syag[mcp] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `neo4j` | Neo4j-push-tuki | `uv tool install "syag[neo4j] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `falkordb` | FalkorDB-push-tuki | `uv tool install "syag[falkordb] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `svg` | SVG-graafin vienti | `uv tool install "syag[svg] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `leiden` | Leiden-yhteisöjen havaitseminen (graspologic Pythonilla < 3.13; natiivi taustajärjestelmä versiossa 3.13+) | `uv tool install "syag[leiden] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `ollama` | Ollama-paikallinen päättely | `uv tool install "syag[ollama] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `openai` | OpenAI / OpenAI-yhteensopivat API:t | `uv tool install "syag[openai] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `gemini` | Google Gemini API | `uv tool install "syag[gemini] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `anthropic` | Anthropic Claude API (`--backend claude`, käyttää `ANTHROPIC_API_KEY`) | `uv tool install "syag[anthropic] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `bedrock` | AWS Bedrock (käyttää IAM:ia, ei API-avainta) | `uv tool install "syag[bedrock] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `azure` | Azure OpenAI Service (`--backend azure`, käyttää `AZURE_OPENAI_API_KEY` + `AZURE_OPENAI_ENDPOINT`) | `uv tool install "syag[openai] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `sql` | SQL-skeeman ekstraktio | `uv tool install "syag[sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `postgres` | Live-PostgreSQL-introspektio (`--postgres DSN`) | `uv tool install "syag[postgres] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `dm` | BYOND DreamMaker `.dm`/`.dme` AST-ekstraktio (voi tarvita C-kääntäjän + `python3-dev`, jos mikään wheel ei vastaa alustaasi) | `uv tool install "syag[dm] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `terraform` | Terraform / HCL `.tf`/`.tfvars`/`.hcl` AST-ekstraktio | `uv tool install "syag[terraform] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `pascal` | Pascal / Delphi `.pas`/`.dpr`/`.dpk`/`.inc` AST-ekstraktio (tarkempia `calls`/`inherits`-kaaria; palaa regex-ekstraktoriin, kun puuttuu) | `uv tool install "syag[pascal] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `ocaml` | OCaml `.ml`/`.mli` AST-ekstraktio | `uv tool install "syag[ocaml] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `commonlisp` | Common Lisp `.lisp`/`.cl`/`.lsp`/`.asd` AST-ekstraktio | `uv tool install "syag[commonlisp] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `robot` | Robot Framework `.robot`/`.resource`-ekstraktio (sarjat, testitapaukset, avainsanat, avainsanakutsut sekä resurssi-/kirjastotuontien kaaret) | `uv tool install "syag[robot] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `chinese` | Kiinalaisen kyselyn segmentointi (jieba) | `uv tool install "syag[chinese] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `all` | Kaikki yllä oleva | `uv tool install "syag[all] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |

</details>

---

## Saa avustajasi käyttämään aina graafia

Aja tämä kerran projektissasi graafin rakentamisen jälkeen:

Aja `syag <platform> install` kerran projektissasi, esimerkiksi `syag claude install` tai `syag codex install` (tai `syag install --platform <name>`).

Tämä kirjoittaa pienen konfiguraatiotiedoston, joka kehottaa avustajaasi konsultoimaan tietograafia koodikantakysymyksissä ja suosimaan rajattuja kyselyitä kuten `syag query "<question>"` koko raportin lukemisen tai raakatiedostojen greppaamisen sijaan.

- **Hook-alustat** (Claude Code, Gemini CLI): hook laukeaa automaattisesti ennen hakutyylisiä työkalukutsuja (ja, Claude Codessa, ennen kuin lähdetiedostoja luetaan yksi kerrallaan Read/Glob-työkaluilla) ja ohjaa avustajaasi graafipolulle.
- **Ohjetiedostoalustat** (Codex, OpenCode, Cursor jne.): pysyvät ohjetiedostot (`AGENTS.md`, `.cursor/rules/` jne.) tarjoavat saman kysely-ensin-ohjauksen.

`GRAPH_REPORT.md` on edelleen käytettävissä laajaan arkkitehtuurikatselmointiin.

Tarkalleen mitkä tiedostot kukin alusta kirjoittaa (CodeBuddyn `CODEBUDDY.md` + `PreToolUse`-hookit, Codexin `AGENTS.md`, Kilon natiivi `.kilo`-liitännäinen, Cursorin `alwaysApply`-sääntö ja niin edelleen) on käsitelty kohdassa **[Aina päällä -asetus](../USER_GUIDE.md)**.

Poistaaksesi syagn kaikilta alustoilta kerralla: `syag uninstall` (lisää `--purge` poistaaksesi myös `syag-out/`). Tai käytä alustakohtaista komentoa (esim. `syag claude uninstall`).

### CLI-taidot vai MCP-ohjeet?

`syag install` -komennon asentamat ohjeet ja ne, jotka tulevat Syag MCP -yhteyden mukana, kuvaavat eri tapoja kysellä graafia:

| Asetus | Käytettävä ohjaus | Kyselyn käyttöoikeus |
|---|---|---|
| Paikallinen CLI ja asennettu avustajataito | `syag install` -komennon kirjoittamat alustaohjeet | Aja `syag query`, `syag path` ja `syag explain` paikallista graafia vasten (`syag-out/` oletuksena). |
| Yhdistetty Syag MCP -palvelin | Yhteyden ohjeet ja kyseisen palvelimen listaamat työkalut | Kutsu listattuja MCP-työkaluja kyseisen yhteyden tarjoamaa graafia vasten. Työkalujen nimet ja kuvaukset tulevat palvelimelta. |

Molemmat kannustavat rajattuihin graafikyselyihin ennen laajoja lähdehakuja. Valitse ohjeet, jotka vastaavat työkaluja, joihin avustajasi todella pääsee käsiksi; kumpikaan lohko ei luo universaalia etusijasääntöä avustajasi ohjetiedostoille. Jos käytät molempia integraatioita, tunnista, mitä graafia kumpikin kyselee, ja valitse ensisijainen kyselypolku sen sijaan, että kopioisit kaksi ehdotonta ohjelohkoa tiedostoon `AGENTS.md`.

`syag install` asentaa paikallisen avustajaintegraation; se ei luo MCP-yhteyttä. MCP-asiakkaan ei tarvitse ajaa paikallisia CLI-kyselyitä käyttääkseen yhdistettyä palvelintaan. Paikallisesti isännöity palvelin tarvitsee edelleen oman Syag-asennuksensa ja graafinsa, kun taas isännöity yhteys voi tarjota graafin, jota ei ole asiakkaan työhakemistossa. Jos odotetut työkalut puuttuvat, tarkista asianmukainen CLI-asennus tai MCP-yhteys sen sijaan, että kohtelisit toisen asetuksen ohjeita keskenään vaihdettavina.

---

## Yhdistä agenttisi MCP:n kautta

Install the local MCP extra from the official source. Configure the client with the absolute path to the installed `syag-mcp` executable and `--graph /absolute/project/syag-out/graph.json`. No hosted account is required. For OpenCode 2.x, see the [release notes](https://github.com/TheHalfMoon/Syag/releases/tag/v0.1.0) and the local guide.

| Työkalu | Mitä se tekee |
|---|---|
| `query_graph` | Esitä kysymys selkokielellä ja saat takaisin relevantin aligraafin |
| `shortest_path` | Jäljitä, miten kaksi solmua liittyvät toisiinsa |
| `get_node` / `get_neighbors` | Hae solmu ja se, mihin se koskettaa |
| `get_community` / `god_nodes` | Havaitut klusterit ja eniten yhteyksiä omaavat keskittymät |
| `get_section` | Lue graafin nimetty alue |
| `graph_stats` | Graafin koko, kielet ja kaarijakauma |

Palvelin tarjoaa myös PR-työkaluja (`list_prs`, `get_pr_impact`, `triage_prs`), jotta agenttisi voi katselmoida pull requestit graafikontekstin kanssa.

---

## Mitä raportissa on

`GRAPH_REPORT.md` tiivistää eniten yhteyksiä omaavat komponentit, alijärjestelmät ja keskeiset polut laajaan arkkitehtuurikatselmointiin. Miten graafi rakennetaan ja mitä se sisältää: **[Miten syag toimii](../USER_GUIDE.md)**.

---

## Mitä tiedostoja se käsittelee: ~40 kieltä

syag jäsentää ~40 ohjelmointikieltä paikallisesti tree-sitter AST:llä, ja kartoittaa dokumentit, PDF-tiedostot, kuvat sekä äänen/videon valinnaisen semanttisen käsittelyn kautta. Täysi lista: **[Tuetut syötteet](../USER_GUIDE.md)**.

---

## Yleiset komennot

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

Katso [täydellinen komentoviite](#full-command-reference) alta.

---

## Tiedostojen ohittaminen

syag kunnioittaa `.gitignore`-tiedostoa ja tukee `--exclude`-malleja sekä projektikohtaista `.syagignore`-tiedostoa. Lisätietoja: **[Konfiguraatio](../USER_GUIDE.md)**.

## Projektikonfiguraatio

Luo `.syagrc` skannausjuureen asetuksille, jotka kuuluvat projektille eivätkä yksittäiselle ajolle. Yksi `key=value` per rivi; `#`-merkillä alkavat rivit ovat kommentteja.

**Monitulkintaiset tiedostopäätteet.** Jotkin päätteet tarkoittavat eri kieliä eri projekteissa: `.inc` on PHP pfSensessä, Pascal Delphi-puussa, SQL tai assembly muualla; `.h` on C tai C++; `.m` on Objective-C tai MATLAB. syagn on valittava yksi globaali oletus, ja kun se valitsee väärin, tiedosto ei epäonnistu: se jäsentyy väärällä kielellä ja tuottaa kourallisen satunnaisia solmuja, joten graafi näyttää täyttyneeltä, vaikka todelliset symbolit puuttuvat. Ilmoita, mitä pääte tarkoittaa reposi kohdalla:

```
# .syagrc
# A language name:
language.inc=php
# Or an extension syag already knows:
language.tpl=.ts
# Baked into the git hooks (see Team setup):
viz_node_limit=0
```

Ilmoitus virtaa luokittelun, ekstraktorin valinnan, kieliopin ja resoluution, tuontien, `syag watch`-komennon ja AST-välimuistin läpi (tiedosto, joka jäsennetään uudelleen eri kielellä, ei koskaan käytä uudelleen vanhaa merkintää), ja saman `.syagrc`-tiedoston lukevat `extract`, `update`, hookit, MCP-palvelin ja `/syag`-taito. Kirjoitusvirhe raportoidaan kerran stderriin ja skannaus jatkuu oletuksilla. Miten ilmoitukset vuorovaikuttavat välimuistin, inkrementaalisten uudelleenrakennusten ja tuontien resoluution kanssa: **[Konfiguraatio](../USER_GUIDE.md)**.

---

## Tiimin asetukset

Committaa tai jaa graafi, niin koko tiimisi kyselee samaa kontekstia, ja katselmoi pull requestit graafikontekstin kanssa. Katso **[Jaa konteksti tiimisi kanssa](../USER_GUIDE.md)** ja **[Katselmoi pull requestit](../USER_GUIDE.md)**.

---

## Graafin käyttö suoraan

AI-avustajasi lisäksi voit kysellä `graph.json`-tiedostoa suoraan CLI:stä komennoilla `syag query`, `syag path` ja `syag explain`. Nimi, joka vastaa useita solmuja, hylätään listaamalla ehdokkaat sen sijaan, että arvattaisiin. Skriptit voivat lukea lopputuloksen paluukoodista: `0` vastaus, `3` monitulkintainen nimi, `4` ei vastaavaa solmua. Katso **[Esitä parempia graafikysymyksiä](../USER_GUIDE.md)** ja **[kyselyviite](../USER_GUIDE.md)**.

---

## Ympäristömuuttujat

Taustajärjestelmiä, API-avaimia, hook-käyttäytymistä ja viritystä ohjataan ympäristömuuttujilla. Täysi taulukko: **[Konfiguraatio](../USER_GUIDE.md)**.

---

## Yksityisyys

- **Kooditiedostot**: käsitellään paikallisesti tree-sitterin kautta. Mikään ei poistu koneeltasi. Pelkkää koodia sisältävä korpus ei vaadi API-avainta: `syag extract` toimii täysin offline-tilassa. Sekarepossa lisää `--code-only` indeksoidaksesi vain koodin ja ohittaaksesi dokumentit/PDF-tiedostot/kuvat, jotka muuten tarvitsisivat LLM:ää.
- **Video / ääni**: litteroidaan paikallisesti faster-whisperillä. Mikään ei poistu koneeltasi.
- **Dokumentit, PDF-tiedostot, kuvat**: lähetetään AI-avustajallesi semanttiseen ekstraktioon (`/syag`-taidon kautta, käyttäen mallia, jota IDE-istuntosi ajaa). Headless `syag extract` vaatii `GEMINI_API_KEY` / `GOOGLE_API_KEY` (Gemini), `MOONSHOT_API_KEY` (Kimi), `ANTHROPIC_API_KEY` (Claude), `OPENAI_API_KEY` (OpenAI), `DEEPSEEK_API_KEY` (DeepSeek), käynnissä olevan Ollama-instanssin (`OLLAMA_BASE_URL`), AWS-tunnistetiedot vakiomuotoisen tarjoajaketjun kautta (Bedrock - ei API-avainta tarvita, käyttää IAM:ia), tai `claude`-CLI-binäärin (Claude Code - ei API-avainta tarvita, käyttää Claude-tilaustasi). `--dedup-llm`-lippu käyttää samaa avainta.
- **Datan sijainti**: `syag extract` tunnistaa automaattisesti, mitä tarjoajaa käyttää sen perusteella, mikä API-avain on asetettu (prioriteetti: Gemini → Kimi → Claude → OpenAI → DeepSeek → Azure → Bedrock → Ollama). Koodille, jolla on datan sijaintivaatimuksia, käytä `--backend ollama` (täysin paikallinen) tai anna eksplisiittinen `--backend`-lippu. Kimi (`MOONSHOT_API_KEY`) reitittää Moonshot AI:n palvelimille Kiinassa.
- **Ei telemetriaa**, ei käytön seurantaa, ei analytiikkaa.
- **Kyselyjen lokitus**: jokainen `syag query`-, `syag path`-, `syag explain`- ja MCP `query_graph`-kutsu lokitetaan tiedostoon `~/.cache/syag-queries.log` JSON Lines -muodossa (aikaleima, kysymys, korpus, palautetut solmut, kesto). Täydellisiä aligraafivastauksia **ei** tallenneta oletuksena. Aseta `SYAG_QUERY_LOG_DISABLE=1` kieltäytyäksesi, tai `SYAG_QUERY_LOG=/dev/null` vaimentaaksesi poistamatta koodipolkua käytöstä.

---

## Vianetsintä

Yleiset asennus- ja ekstraktio-ongelmat ja niiden korjaukset: **[Vianetsintä](../USER_GUIDE.md)**.

---

## Täydellinen komentoviite

Jokainen komento ja lippu, esimerkkien kera: **[CLI-viite](../USER_GUIDE.md)**.

---

## Reference additions

See [the full technical reference](../REFERENCE.md) for additional labeling limits, query configuration, the latest CLI options and examples. Hosted features are outside the local release. The original translated technical material is adapted from the licensed donor; native-language review is pending. The bare install command defaults to Claude Code; select your platform explicitly. Set SYAG_BACKEND=none for deterministic code-only use, because a backend can be auto-detected. Prefer the local guide for the current tested workflow.
