# Syag — Démarrage rapide

Syag transforme le code source et les documents locaux en un graphe de connaissances interrogeable pour les développeurs et assistants de programmation.

## Installation

Installez Git et uv. Le paquet n’est pas encore publié sur PyPI ; utilisez la source officielle.

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"
syag --help
~~~

## Analyse locale

Dans le dossier du projet, définissez le backend sur none. L’analyse du code ne nécessite alors ni modèle ni API payante.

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

## Recherche et intégration

Remplacez les noms de fonctions par ceux de votre projet et choisissez uniquement l’intégration nécessaire. Vérifiez les résultats.

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## En savoir plus

Ollama peut être configuré localement pour les documents. Le guide complet couvre MCP, les exports, les mises à jour et la confidentialité. Le site et le service hébergé ne sont pas encore inclus.

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)

---

## What it does

Ce que vous obtenez d'emblée :

| Capacité | Ce que vous obtenez |
|---|---|
| **Composants les plus connectés** | Les concepts par lesquels tout transite — les hubs du graphe (aussi appelés *god nodes*) |
| **Sous-systèmes** | Le graphe découpé en groupes cohérents (Leiden *communautés*), chacun avec une étiquette sans LLM |
| **Liens inter-fichiers** | `calls` / `imports` / `inherits` / `mixes_in` résolus à travers ~40 langages via l'AST de tree-sitter |
| **Query, path, explain** | Posez une question, tracez le chemin entre deux choses, ou expliquez un concept, le tout sur `graph.json` |
| **Justification + réf. doc** | Les commentaires `# NOTE:` / `# WHY:` et les citations ADR/RFC deviennent des nœuds de première classe liés au code |
| **Au-delà du code** | Documents, PDF, images et vidéo/audio sont tous cartographiés dans le même graphe |
| **Local-first** | Le code est analysé localement avec tree-sitter (pas de LLM, rien ne quitte votre machine) ; seule la passe sémantique sur les documents/médias appelle un backend, et seulement si vous en configurez un |

---

## Quand recourir à Syag

Recourez au graphe lorsque vous devez comprendre une base de code, et pas seulement la parcourir :

| Situation | Quoi demander à Syag |
|---|---|
| Rejoindre un projet inconnu | « Expliquez comment les principaux composants sont reliés. » |
| Modifier un composant partagé | « Tracez ses appelants et ses dépendances. » |
| Enquêter sur un bug | « Montrez le chemin entre cet endpoint et le stockage. » |
| Revenir sur un travail antérieur | « Trouvez les décisions de conception et les notes pertinentes. » |

---

## Prerequisites

| Exigence | Minimum | Vérifier | Installer |
|---|---|---|---|
| Python | 3.11.5–3.14 | `python --version` | [python.org](https://www.python.org/downloads/) |
| uv *(recommandé)* | toute version | `uv --version` | `curl -LsSf https://astral.sh/uv/install.sh \| sh` |
| pipx *(alternative)* | toute version | `pipx --version` | `pip install pipx` |

**Installation rapide sur macOS (Homebrew) :**
```bash
brew install python@3.12 uv
```

**Installation rapide sur Windows :**
```powershell
winget install astral-sh.uv
```

**Ubuntu/Debian :**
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

Ensuite, exécutez `syag install` une fois. Il détecte quel assistant vous utilisez et enregistre la skill, il n'y a donc aucune configuration par assistant. Ouvrez votre assistant IA et tapez `/syag .`

Pour installer la skill de l'assistant dans le dépôt courant plutôt que dans votre
profil utilisateur, ajoutez `--project` :

```bash
syag install --project
syag install --project --platform codex
```

Les installations à portée projet écrivent sous le répertoire courant, par exemple
`.claude/skills/syag/SKILL.md` ou `.agents/skills/syag/SKILL.md` (plus un
sidecar `references/` que la skill charge à la demande), et
affichent une indication `git add` pour les fichiers qui peuvent être commités.
Les commandes par plateforme qui prennent en charge les installations à portée projet acceptent la même option,
par exemple `syag claude install --project` ou `syag codex install --project`.

> [!TIP]
> Vous tombez sur `command not found`, un souci `pip` sur Mac/Windows, du quoting PowerShell, l'usage de `uvx`, des bizarreries de PATH avec les git-hooks, ou le mode strict ? Voir **[Installation](../USER_GUIDE.md)** et **[Troubleshooting](../USER_GUIDE.md)**.

<details>
<summary><b>Pick your platform</b> (20+ assistants, click to expand)</summary>

| Plateforme | Commande d'installation |
|----------|----------------|
| Claude Code (Linux/Mac) | `syag install` |
| Claude Code (Windows) | `syag install` (détecté automatiquement) ou `syag install --platform windows` |
| CodeBuddy | `syag install --platform codebuddy` |
| Codex | `syag install --platform codex` (invoquer avec `$syag`) |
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
| Agent Skills (multi-frameworks) | `syag install --platform agents` (alias `--platform skills`) |
| Kiro IDE/CLI | `syag kiro install` |
| Pi coding agent | `syag install --platform pi`, plus `syag pi guard install` pour le garde natif |
| Cursor | `syag cursor install` |
| Devin CLI | `syag devin install` |
| Google Antigravity | `syag antigravity install` |

Les utilisateurs de Codex ont aussi besoin de `multi_agent = true` sous `[features]` dans `~/.codex/config.toml` pour l'extraction parallèle. CodeBuddy utilise le même mécanisme d'outil Agent et de hook PreToolUse que Claude Code. Factory Droid utilise l'outil `Task` pour le dispatch parallèle des sous-agents. OpenClaw et Aider utilisent une extraction séquentielle (la prise en charge des agents parallèles en est encore à ses débuts sur ces plateformes). Trae utilise l'outil Agent pour le dispatch parallèle des sous-agents et ne prend **pas** en charge les hooks `PreToolUse`, donc AGENTS.md est le mécanisme toujours actif.

`--platform agents` (alias `--platform skills`) cible les emplacements génériques et multi-frameworks d'[Agent-Skills](https://github.com/anthropics/skills) : le `~/.agents/skills/` global de l'utilisateur défini par la spécification (lu par `npx skills` et les frameworks conformes à la spécification) pour une installation globale, et `./.agents/skills/` pour une installation projet (`--project`). Le `syag install` nu reste mono-plateforme (Claude Code) par conception : utilisez la plateforme nommée `agents` lorsque vous voulez que la skill soit découvrable par n'importe quel framework qui lit `.agents/skills`.

Pi n'a pas de hook `PreToolUse`, donc `syag pi guard install` enregistre une extension Pi native (via le propre `pi install <package directory>` de Pi) qui exécute le `syag hook-guard` installé avant les appels `read`, `grep`, `find` et les appels `bash` de type recherche de Pi. Les décisions de graphe frais/périmé et le refus de lecture indexée une fois par session via `SYAG_HOOK_STRICT=1` proviennent de cette même politique, de sorte que Pi reproduit le comportement de hook de Claude Code ; les consignes arrivent sous forme de message d'orientation `<system-reminder source="syag">`. Il nécessite Pi 0.58.4 ou plus récent : les versions antérieures laissent un message d'orientation sauter le reste d'un lot d'appels d'outils parallèles. Le paquet est livré à l'intérieur de l'installation de Syag, installez donc Syag de façon persistante (`uv tool install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` ou `pipx install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"`, pas `uvx`), redémarrez Pi après l'installation ou la mise à niveau, et retirez-le avec `syag pi guard uninstall`. Seules les cibles de fichiers locaux sont inspectées ; le hook a besoin de `syag` sur une entrée `PATH` absolue en dehors du projet, est borné à un appel de deux secondes, 256 KiB-in/64 KiB-out, et échoue en mode ouvert. Le même paquet se charge aussi dans [Oh My Pi](https://github.com/can1357/oh-my-pi) : `omp plugin install "$(syag pi guard path)"`. Le chemin enregistré contient la version de Python et le venv, donc réexécutez `syag pi guard install` après avoir changé l'un ou l'autre, et retirez l'ancienne entrée avec `pi remove <old path>`.

> Codex utilise `$syag` au lieu de `/syag`.

</details>

<details>
<summary><b>Optional extras</b> (install only what you need)</summary>

| Extra | Ce qu'il ajoute | Installer |
|---|---|---|
| `pdf` | Extraction de PDF | `uv tool install "syag[pdf] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `office` | Prise en charge de `.docx` et `.xlsx` | `uv tool install "syag[office] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `google` | Rendu de Google Sheets | `uv tool install "syag[google] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `video` | Transcription vidéo/audio (faster-whisper + yt-dlp) | `uv tool install "syag[video] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `mcp` | Serveur MCP stdio | `uv tool install "syag[mcp] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `neo4j` | Prise en charge du push Neo4j | `uv tool install "syag[neo4j] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `falkordb` | Prise en charge du push FalkorDB | `uv tool install "syag[falkordb] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `svg` | Export du graphe en SVG | `uv tool install "syag[svg] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `leiden` | Détection de communautés Leiden (graspologic sur Python < 3.13 ; backend natif sur 3.13+) | `uv tool install "syag[leiden] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `ollama` | Inférence locale Ollama | `uv tool install "syag[ollama] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `openai` | API OpenAI / compatibles OpenAI | `uv tool install "syag[openai] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `gemini` | API Google Gemini | `uv tool install "syag[gemini] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `anthropic` | API Anthropic Claude (`--backend claude`, utilise `ANTHROPIC_API_KEY`) | `uv tool install "syag[anthropic] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `bedrock` | AWS Bedrock (utilise IAM, pas de clé d'API) | `uv tool install "syag[bedrock] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `azure` | Azure OpenAI Service (`--backend azure`, utilise `AZURE_OPENAI_API_KEY` + `AZURE_OPENAI_ENDPOINT`) | `uv tool install "syag[openai] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `sql` | Extraction de schémas SQL | `uv tool install "syag[sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `postgres` | Introspection PostgreSQL en direct (`--postgres DSN`) | `uv tool install "syag[postgres] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `dm` | Extraction AST BYOND DreamMaker `.dm`/`.dme` (peut nécessiter un compilateur C + `python3-dev` si aucun wheel ne correspond à votre plateforme) | `uv tool install "syag[dm] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `terraform` | Extraction AST Terraform / HCL `.tf`/`.tfvars`/`.hcl` | `uv tool install "syag[terraform] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `pascal` | Extraction AST Pascal / Delphi `.pas`/`.dpr`/`.dpk`/`.inc` (arêtes `calls`/`inherits` plus précises ; se rabat sur un extracteur regex en son absence) | `uv tool install "syag[pascal] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `ocaml` | Extraction AST OCaml `.ml`/`.mli` | `uv tool install "syag[ocaml] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `commonlisp` | Extraction AST Common Lisp `.lisp`/`.cl`/`.lsp`/`.asd` | `uv tool install "syag[commonlisp] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `robot` | Extraction Robot Framework `.robot`/`.resource` (suites, cas de test, keywords, arêtes d'appel de keyword et d'import de ressource/bibliothèque) | `uv tool install "syag[robot] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `chinese` | Segmentation des requêtes en chinois (jieba) | `uv tool install "syag[chinese] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `all` | Tout ce qui précède | `uv tool install "syag[all] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |

</details>

---

## Make your assistant always use the graph

Exécutez ceci une fois dans votre projet après avoir construit un graphe :

Exécutez `syag <platform> install` une fois dans votre projet, par exemple `syag claude install` ou `syag codex install` (ou `syag install --platform <name>`).

Cela écrit un petit fichier de configuration qui indique à votre assistant de consulter le graphe de connaissances pour les questions sur la base de code, en préférant des requêtes ciblées comme `syag query "<question>"` à la lecture du rapport complet ou au grep de fichiers bruts.

- **Plateformes à hooks** (Claude Code, Gemini CLI) : un hook se déclenche automatiquement avant les appels d'outils de type recherche (et, sur Claude Code, avant de lire les fichiers source un par un via les outils Read/Glob) et oriente votre assistant vers le chemin du graphe.
- **Plateformes à fichiers d'instructions** (Codex, OpenCode, Cursor, etc.) : des fichiers d'instructions persistants (`AGENTS.md`, `.cursor/rules/`, etc.) fournissent les mêmes consignes de requête d'abord.

`GRAPH_REPORT.md` reste disponible pour une revue d'architecture globale.

Exactement quels fichiers chaque plateforme écrit (le `CODEBUDDY.md` + les hooks `PreToolUse` de CodeBuddy, l'`AGENTS.md` de Codex, le plugin natif `.kilo` de Kilo, la règle `alwaysApply` de Cursor, et ainsi de suite) est couvert dans **[Always-on setup](../USER_GUIDE.md)**.

Pour retirer syag de toutes les plateformes d'un coup : `syag uninstall` (ajoutez `--purge` pour supprimer aussi `syag-out/`). Ou utilisez la commande par plateforme (par ex. `syag claude uninstall`).

### CLI skills or MCP instructions?

Les instructions installées par `syag install` et celles fournies avec une connexion Syag MCP décrivent différentes façons d'interroger un graphe :

| Configuration | Consigne à utiliser | Accès aux requêtes |
|---|---|---|
| CLI locale et skill d'assistant installée | Les instructions de plateforme écrites par `syag install` | Exécutez `syag query`, `syag path` et `syag explain` contre le graphe local (`syag-out/` par défaut). |
| Serveur Syag MCP connecté | Les instructions de la connexion et les outils listés par ce serveur | Appelez les outils MCP listés contre le graphe servi par cette connexion. Les noms et descriptions des outils proviennent du serveur. |

Les deux encouragent les requêtes de graphe ciblées avant les recherches de source larges. Choisissez les instructions qui correspondent aux outils auxquels votre assistant peut réellement accéder ; aucun des deux blocs n'établit de règle de préséance universelle pour les fichiers d'instructions de votre assistant. Si vous utilisez les deux intégrations, identifiez quel graphe chacune interroge et choisissez un chemin de requête principal plutôt que de copier deux blocs d'instructions inconditionnels dans `AGENTS.md`.

`syag install` installe l'intégration locale de l'assistant ; il n'établit pas de connexion MCP. Un client MCP n'a pas besoin d'exécuter des requêtes CLI locales pour utiliser son serveur connecté. Un serveur hébergé localement a toujours besoin de sa propre installation de Syag et de son propre graphe, tandis qu'une connexion hébergée peut servir un graphe qui n'est pas présent dans le répertoire de travail du client. Si les outils attendus sont manquants, vérifiez l'installation CLI ou la connexion MCP concernée plutôt que de traiter les instructions de l'autre configuration comme interchangeables.

---

## Connectez votre assistant via MCP

Install the local MCP extra from the official source. Configure the client with the absolute path to the installed `syag-mcp` executable and `--graph /absolute/project/syag-out/graph.json`. No hosted account is required. For OpenCode 2.x, see the [release notes](https://github.com/TheHalfMoon/Syag/releases/tag/v0.1.0) and the local guide.

| Outil | Ce qu'il fait |
|---|---|
| `query_graph` | Posez une question en langage naturel et récupérez le sous-graphe pertinent |
| `shortest_path` | Retracer comment deux nœuds se connectent |
| `get_node` / `get_neighbors` | Rechercher un nœud et ce avec quoi il est en contact |
| `get_community` / `god_nodes` | Communautés détectées et les hubs les plus connectés |
| `get_section` | Lire une région étiquetée du graphe |
| `graph_stats` | Taille, langages et répartition des arêtes du graphe |

Le serveur expose aussi des outils de PR (`list_prs`, `get_pr_impact`, `triage_prs`) pour que votre assistant puisse examiner les pull requests avec le contexte du graphe.

---

## What's in the report

`GRAPH_REPORT.md` résume les composants les plus connectés, les sous-systèmes et les chemins clés pour une revue d'architecture globale. Comment le graphe est construit et ce qu'il contient : **[How syag works](../USER_GUIDE.md)**.

---

## What files it handles: ~40 languages

syag analyse ~40 langages de programmation localement avec l'AST de tree-sitter, et cartographie les documents, PDF, images et audio/vidéo via une passe sémantique optionnelle. Liste complète : **[Supported inputs](../USER_GUIDE.md)**.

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

Voir la [référence complète des commandes](#full-command-reference) ci-dessous.

---

## Ignoring files

syag respecte `.gitignore` et prend en charge les motifs `--exclude` ainsi qu'un fichier de projet `.syagignore`. Détails : **[Configuration](../USER_GUIDE.md)**.

## Project configuration

Créez un `.syagrc` dans la racine de scan pour les réglages qui appartiennent au projet plutôt qu'à une seule exécution. Un `key=value` par ligne ; les lignes commençant par `#` sont des commentaires.

**Extensions ambiguës.** Certaines extensions désignent des langages différents selon les projets : `.inc` est du PHP sur pfSense, du Pascal dans une arborescence Delphi, du SQL ou de l'assembleur ailleurs ; `.h` est du C ou du C++ ; `.m` est de l'Objective-C ou du MATLAB. syag doit choisir une valeur par défaut globale, et lorsqu'il choisit mal le fichier n'échoue pas : il est analysé comme le mauvais langage et produit une poignée de nœuds accessoires, de sorte que le graphe semble peuplé alors que les vrais symboles sont absents. Déclarez ce que l'extension signifie dans votre dépôt :

```
# .syagrc
# A language name:
language.inc=php
# Or an extension syag already knows:
language.tpl=.ts
# Baked into the git hooks (see Team setup):
viz_node_limit=0
```

La déclaration traverse la classification, la sélection d'extracteur, la grammaire et la résolution, les imports, `syag watch` et le cache AST (un fichier réanalysé sous un langage différent ne réutilise jamais l'ancienne entrée), et le même `.syagrc` est lu par `extract`, `update`, les hooks, le serveur MCP et la skill `/syag`. Une faute de frappe est signalée une fois sur stderr et le scan se poursuit avec les valeurs par défaut. Comment les déclarations interagissent avec la mise en cache, les reconstructions incrémentales et la résolution des imports : **[Configuration](../USER_GUIDE.md)**.

---

## Team setup

Commitez ou partagez le graphe pour que toute votre équipe interroge le même contexte, et relisez les pull requests avec le contexte du graphe. Voir **[Share context with your team](../USER_GUIDE.md)** et **[Review pull requests](../USER_GUIDE.md)**.

---

## Using the graph directly

Au-delà de votre assistant IA, interrogez `graph.json` directement depuis la CLI avec `syag query`, `syag path` et `syag explain`. Un nom qui correspond à plusieurs nœuds est refusé avec les candidats listés plutôt que deviné. Les scripts peuvent lire le résultat depuis le code de sortie : `0` une réponse, `3` un nom ambigu, `4` aucun nœud correspondant. Voir **[Ask better graph questions](../USER_GUIDE.md)** et la **[query reference](../USER_GUIDE.md)**.

---

## Environment variables

Les backends, les clés d'API, le comportement des hooks et les réglages sont contrôlés par des variables d'environnement. Tableau complet : **[Configuration](../USER_GUIDE.md)**.

---

## Privacy

- **Fichiers de code** : traités localement via tree-sitter. Rien ne quitte votre machine. Un corpus composé uniquement de code ne nécessite aucune clé d'API : `syag extract` tourne entièrement hors ligne. Sur un dépôt mixte, ajoutez `--code-only` pour n'indexer que le code et ignorer les documents/PDF/images qui nécessiteraient autrement un LLM.
- **Vidéo / audio** : transcrits localement avec faster-whisper. Rien ne quitte votre machine.
- **Documents, PDF, images** : envoyés à votre assistant IA pour une extraction sémantique (via la skill `/syag`, en utilisant le modèle que votre session IDE exécute). En mode headless, `syag extract` nécessite `GEMINI_API_KEY` / `GOOGLE_API_KEY` (Gemini), `MOONSHOT_API_KEY` (Kimi), `ANTHROPIC_API_KEY` (Claude), `OPENAI_API_KEY` (OpenAI), `DEEPSEEK_API_KEY` (DeepSeek), une instance Ollama en cours d'exécution (`OLLAMA_BASE_URL`), des identifiants AWS via la chaîne de fournisseurs standard (Bedrock : pas de clé d'API nécessaire, utilise IAM), ou le binaire CLI `claude` (Claude Code : pas de clé d'API nécessaire, utilise votre abonnement Claude). L'option `--dedup-llm` utilise la même clé.
- **Résidence des données** : `syag extract` détecte automatiquement quel fournisseur utiliser en fonction de la clé d'API définie (priorité : Gemini → Kimi → Claude → OpenAI → DeepSeek → Azure → Bedrock → Ollama). Pour du code soumis à des exigences de résidence des données, utilisez `--backend ollama` (entièrement local) ou passez une option `--backend` explicite. Kimi (`MOONSHOT_API_KEY`) achemine vers les serveurs de Moonshot AI en Chine.
- **Pas de télémétrie**, pas de suivi d'utilisation, pas d'analytique.
- **Journalisation des requêtes** : chaque appel `syag query`, `syag path`, `syag explain` et MCP `query_graph` est journalisé dans `~/.cache/syag-queries.log` au format JSON Lines (horodatage, question, corpus, nœuds renvoyés, durée). Les réponses complètes du sous-graphe ne sont **pas** stockées par défaut. Définissez `SYAG_QUERY_LOG_DISABLE=1` pour vous désinscrire, ou `SYAG_QUERY_LOG=/dev/null` pour le rendre silencieux sans désactiver le chemin de code.

---

## Troubleshooting

Problèmes courants d'installation et d'extraction et leurs correctifs : **[Troubleshooting](../USER_GUIDE.md)**.

---

## Full command reference

Chaque commande et chaque option, avec des exemples : **[CLI reference](../USER_GUIDE.md)**.

---

## Reference additions

See [the full technical reference](../REFERENCE.md) for additional labeling limits, query configuration, the latest CLI options and examples. Hosted features are outside the local release. The original translated technical material is adapted from the licensed donor; native-language review is pending. The bare install command defaults to Claude Code; select your platform explicitly. Set SYAG_BACKEND=none for deterministic code-only use, because a backend can be auto-detected. Prefer the local guide for the current tested workflow.
