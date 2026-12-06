# Syag — Γρήγορη εκκίνηση

Το Syag μετατρέπει τοπικό πηγαίο κώδικα και έγγραφα σε γράφο γνώσης με δυνατότητα αναζήτησης για προγραμματιστές και βοηθούς κώδικα.

## Εγκατάσταση

Εγκαταστήστε Git και uv. Το πακέτο δεν έχει ακόμη δημοσιευτεί στο PyPI· χρησιμοποιήστε την επίσημη πηγή.

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"
syag --help
~~~

## Τοπική ανάλυση

Στον κατάλογο του έργου ορίστε το backend σε none. Η ανάλυση κώδικα δεν χρειάζεται μοντέλο ή πληρωμένο API.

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

## Αναζήτηση και ενσωμάτωση

Αντικαταστήστε τα ονόματα συναρτήσεων με αυτά του έργου σας και επιλέξτε μόνο την κατάλληλη ενσωμάτωση. Επαληθεύστε τα αποτελέσματα.

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## Περισσότερες πληροφορίες

Για έγγραφα μπορείτε να ρυθμίσετε τοπικό Ollama. Ο πλήρης οδηγός καλύπτει MCP, εξαγωγές, ενημερώσεις και ιδιωτικότητα. Ο ιστότοπος και η φιλοξενούμενη υπηρεσία δεν περιλαμβάνονται ακόμη.

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)

---

## Τι κάνει

Τι λαμβάνετε εκτός συσκευασίας:

| Δυνατότητα | Τι λαμβάνετε |
|---|---|
| **Τα πιο συνδεδεμένα στοιχεία** | Οι έννοιες μέσα από τις οποίες ρέουν όλα — οι κεντρικοί κόμβοι (hubs) του γράφου (γνωστά και ως *god nodes*) |
| **Υποσυστήματα** | Ο γράφος χωρισμένος σε συνεκτικές ομάδες (Leiden *communities*), καθεμία με ετικέτα χωρίς LLM |
| **Σύνδεσμοι μεταξύ αρχείων** | `calls` / `imports` / `inherits` / `mixes_in` επιλυμένοι σε ~40 γλώσσες μέσω tree-sitter AST |
| **Query, path, explain** | Κάντε μια ερώτηση, εντοπίστε τη διαδρομή μεταξύ δύο πραγμάτων, ή εξηγήστε μία έννοια, όλα πάνω στο `graph.json` |
| **Σκεπτικό + αναφορές εγγράφων** | Τα σχόλια `# NOTE:` / `# WHY:` και οι παραπομπές ADR/RFC γίνονται κόμβοι πρώτης κατηγορίας συνδεδεμένοι με τον κώδικα |
| **Πέρα από τον κώδικα** | Έγγραφα, PDF, εικόνες, και βίντεο/ήχος χαρτογραφούνται όλα στον ίδιο γράφο |
| **Local-first** | Ο κώδικας αναλύεται τοπικά με tree-sitter (χωρίς LLM, τίποτα δεν φεύγει από το μηχάνημά σας)· μόνο το σημασιολογικό πέρασμα πάνω σε έγγραφα/μέσα καλεί ένα backend, και μόνο αν διαμορφώσετε ένα |

---

## Πότε να στραφείτε στο Syag

Στραφείτε στον γράφο όταν χρειάζεται να κατανοήσετε μια βάση κώδικα, όχι απλώς να τη διαβάσετε από την αρχή ως το τέλος:

| Κατάσταση | Τι να ρωτήσετε το Syag |
|---|---|
| Ένταξη σε ένα άγνωστο έργο | "Εξηγήστε πώς συνδέονται τα κύρια στοιχεία." |
| Αλλαγή ενός κοινόχρηστου στοιχείου | "Εντοπίστε τους καλούντες και τις εξαρτήσεις του." |
| Διερεύνηση ενός σφάλματος | "Δείξτε τη διαδρομή μεταξύ αυτού του σημείου πρόσβασης και της αποθήκευσης." |
| Επανεξέταση προηγούμενης εργασίας | "Βρείτε τις σχετικές αποφάσεις σχεδίασης και σημειώσεις." |

---

## Προαπαιτούμενα

| Απαίτηση | Ελάχιστο | Έλεγχος | Εγκατάσταση |
|---|---|---|---|
| Python | 3.11.5–3.14 | `python --version` | [python.org](https://www.python.org/downloads/) |
| uv *(συνιστάται)* | οποιαδήποτε | `uv --version` | `curl -LsSf https://astral.sh/uv/install.sh \| sh` |
| pipx *(εναλλακτικά)* | οποιαδήποτε | `pipx --version` | `pip install pipx` |

**Γρήγορη εγκατάσταση macOS (Homebrew):**
```bash
brew install python@3.12 uv
```

**Γρήγορη εγκατάσταση Windows:**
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

Στη συνέχεια εκτελέστε `syag install` μία φορά. Εντοπίζει ποιον βοηθό εκτελείτε και καταχωρεί το skill, οπότε δεν υπάρχει ρύθμιση ανά βοηθό. Ανοίξτε τον βοηθό AI σας και πληκτρολογήστε `/syag .`

Για να εγκαταστήσετε το skill του βοηθού στο τρέχον αποθετήριο αντί στο προφίλ χρήστη σας, προσθέστε `--project`:

```bash
syag install --project
syag install --project --platform codex
```

Οι εγκαταστάσεις με εμβέλεια έργου γράφουν κάτω από τον τρέχοντα κατάλογο, για παράδειγμα `.claude/skills/syag/SKILL.md` ή `.agents/skills/syag/SKILL.md` (συν ένα sidecar `references/` που το skill φορτώνει κατ' απαίτηση), και εκτυπώνουν μια υπόδειξη `git add` για αρχεία που μπορούν να γίνουν commit. Οι εντολές ανά πλατφόρμα που υποστηρίζουν εγκαταστάσεις με εμβέλεια έργου δέχονται την ίδια σημαία, για παράδειγμα `syag claude install --project` ή `syag codex install --project`.

> [!TIP]
> Αντιμετωπίζετε `command not found`, ένα πρόβλημα `pip` σε Mac/Windows, quoting στο PowerShell, χρήση `uvx`, ιδιαιτερότητες PATH σε git-hook, ή strict mode; Δείτε **[Installation](../USER_GUIDE.md)** και **[Troubleshooting](../USER_GUIDE.md)**.

<details>
<summary><b>Επιλέξτε την πλατφόρμα σας</b> (20+ βοηθοί, κάντε κλικ για ανάπτυξη)</summary>

| Πλατφόρμα | Εντολή εγκατάστασης |
|----------|----------------|
| Claude Code (Linux/Mac) | `syag install` |
| Claude Code (Windows) | `syag install` (αυτόματα εντοπισμένο) ή `syag install --platform windows` |
| CodeBuddy | `syag install --platform codebuddy` |
| Codex | `syag install --platform codex` (καλέστε με `$syag`) |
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
| Agent Skills (cross-framework) | `syag install --platform agents` (ψευδώνυμο `--platform skills`) |
| Kiro IDE/CLI | `syag kiro install` |
| Pi coding agent | `syag install --platform pi`, συν `syag pi guard install` για τον εγγενή guard |
| Cursor | `syag cursor install` |
| Devin CLI | `syag devin install` |
| Google Antigravity | `syag antigravity install` |

Οι χρήστες Codex χρειάζονται επίσης `multi_agent = true` κάτω από `[features]` στο `~/.codex/config.toml` για παράλληλη εξαγωγή. Το CodeBuddy χρησιμοποιεί τον ίδιο μηχανισμό Agent tool και PreToolUse hook με το Claude Code. Το Factory Droid χρησιμοποιεί το εργαλείο `Task` για παράλληλη αποστολή subagent. Το OpenClaw και το Aider χρησιμοποιούν σειριακή εξαγωγή (η υποστήριξη παράλληλων agent είναι ακόμη πρώιμη σε αυτές τις πλατφόρμες). Το Trae χρησιμοποιεί το Agent tool για παράλληλη αποστολή subagent και **δεν** υποστηρίζει `PreToolUse` hooks, οπότε το AGENTS.md είναι ο πάντα ενεργός μηχανισμός.

Το `--platform agents` (ψευδώνυμο `--platform skills`) στοχεύει τις γενικές τοποθεσίες [Agent-Skills](https://github.com/anthropics/skills) πολλαπλών framework: το user-global `~/.agents/skills/` της προδιαγραφής (διαβάζεται από `npx skills` και framework συμβατά με την προδιαγραφή) για μια καθολική εγκατάσταση, και το `./.agents/skills/` για μια εγκατάσταση έργου (`--project`). Το σκέτο `syag install` παραμένει μίας πλατφόρμας (Claude Code) εκ σχεδιασμού: χρησιμοποιήστε την ονομασμένη πλατφόρμα `agents` όταν θέλετε το skill να είναι ανιχνεύσιμο από οποιοδήποτε framework διαβάζει `.agents/skills`.

Το Pi δεν έχει `PreToolUse` hook, οπότε το `syag pi guard install` καταχωρεί μια εγγενή επέκταση Pi (μέσω του ίδιου του `pi install <package directory>` του Pi) που εκτελεί το εγκατεστημένο `syag hook-guard` πριν από τις κλήσεις `read`, `grep`, `find` και τύπου αναζήτησης `bash` του Pi. Οι αποφάσεις φρέσκου/παλαιού γράφου και η άρνηση indexed-read μία φορά ανά συνεδρία με `SYAG_HOOK_STRICT=1` προέρχονται από την ίδια πολιτική, οπότε το Pi ταιριάζει με τη συμπεριφορά hook του Claude Code· η καθοδήγηση φτάνει ως μήνυμα κατεύθυνσης `<system-reminder source="syag">`. Χρειάζεται Pi 0.58.4 ή νεότερο: παλαιότερες εκδόσεις επέτρεπαν σε ένα μήνυμα κατεύθυνσης να παρακάμπτει το υπόλοιπο μιας παράλληλης παρτίδας κλήσεων εργαλείων. Το πακέτο παρέχεται μέσα στην εγκατάσταση Syag, οπότε εγκαταστήστε το Syag μόνιμα (`uv tool install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` ή `pipx install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"`, όχι `uvx`), επανεκκινήστε το Pi μετά την εγκατάσταση ή την αναβάθμιση, και αφαιρέστε το με `syag pi guard uninstall`. Επιθεωρούνται μόνο τοπικοί στόχοι αρχείων· το hook χρειάζεται το `syag` σε μια απόλυτη καταχώρηση `PATH` εκτός του έργου, περιορίζεται σε κλήση δύο δευτερολέπτων, 256 KiB-in/64 KiB-out, και αποτυγχάνει ανοιχτά (fails open). Το ίδιο πακέτο φορτώνεται επίσης στο [Oh My Pi](https://github.com/can1357/oh-my-pi): `omp plugin install "$(syag pi guard path)"`. Η καταχωρημένη διαδρομή περιέχει την έκδοση Python και το venv, οπότε εκτελέστε ξανά το `syag pi guard install` μετά την αλλαγή οποιουδήποτε από τα δύο, και αφαιρέστε την παλιά καταχώρηση με `pi remove <old path>`.

> Το Codex χρησιμοποιεί `$syag` αντί για `/syag`.

</details>

<details>
<summary><b>Προαιρετικά extras</b> (εγκαταστήστε μόνο ό,τι χρειάζεστε)</summary>

| Extra | Τι προσθέτει | Εγκατάσταση |
|---|---|---|
| `pdf` | εξαγωγή PDF | `uv tool install "syag[pdf] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `office` | υποστήριξη `.docx` και `.xlsx` | `uv tool install "syag[office] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `google` | απόδοση Google Sheets | `uv tool install "syag[google] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `video` | μεταγραφή βίντεο/ήχου (faster-whisper + yt-dlp) | `uv tool install "syag[video] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `mcp` | διακομιστής MCP stdio | `uv tool install "syag[mcp] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `neo4j` | υποστήριξη push Neo4j | `uv tool install "syag[neo4j] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `falkordb` | υποστήριξη push FalkorDB | `uv tool install "syag[falkordb] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `svg` | εξαγωγή γράφου SVG | `uv tool install "syag[svg] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `leiden` | εντοπισμός κοινοτήτων Leiden (graspologic σε Python < 3.13· εγγενές backend σε 3.13+) | `uv tool install "syag[leiden] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `ollama` | τοπική εξαγωγή συμπερασμάτων Ollama | `uv tool install "syag[ollama] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `openai` | OpenAI / APIs συμβατά με OpenAI | `uv tool install "syag[openai] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `gemini` | API Google Gemini | `uv tool install "syag[gemini] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `anthropic` | API Anthropic Claude (`--backend claude`, χρησιμοποιεί `ANTHROPIC_API_KEY`) | `uv tool install "syag[anthropic] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `bedrock` | AWS Bedrock (χρησιμοποιεί IAM, χωρίς κλειδί API) | `uv tool install "syag[bedrock] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `azure` | Azure OpenAI Service (`--backend azure`, χρησιμοποιεί `AZURE_OPENAI_API_KEY` + `AZURE_OPENAI_ENDPOINT`) | `uv tool install "syag[openai] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `sql` | εξαγωγή σχήματος SQL | `uv tool install "syag[sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `postgres` | ζωντανή ενδοσκόπηση PostgreSQL (`--postgres DSN`) | `uv tool install "syag[postgres] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `dm` | εξαγωγή AST BYOND DreamMaker `.dm`/`.dme` (μπορεί να χρειαστεί μεταγλωττιστής C + `python3-dev` αν δεν ταιριάζει wheel με την πλατφόρμα σας) | `uv tool install "syag[dm] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `terraform` | εξαγωγή AST Terraform / HCL `.tf`/`.tfvars`/`.hcl` | `uv tool install "syag[terraform] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `pascal` | εξαγωγή AST Pascal / Delphi `.pas`/`.dpr`/`.dpk`/`.inc` (πιο ακριβείς ακμές `calls`/`inherits`· επιστρέφει σε έναν εξαγωγέα regex όταν απουσιάζει) | `uv tool install "syag[pascal] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `ocaml` | εξαγωγή AST OCaml `.ml`/`.mli` | `uv tool install "syag[ocaml] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `commonlisp` | εξαγωγή AST Common Lisp `.lisp`/`.cl`/`.lsp`/`.asd` | `uv tool install "syag[commonlisp] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `robot` | εξαγωγή Robot Framework `.robot`/`.resource` (σουίτες, test cases, keywords, ακμές keyword-call και resource/library import) | `uv tool install "syag[robot] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `chinese` | κατάτμηση ερωτημάτων κινεζικών (jieba) | `uv tool install "syag[chinese] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `all` | Όλα τα παραπάνω | `uv tool install "syag[all] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |

</details>

---

## Κάντε τον βοηθό σας να χρησιμοποιεί πάντα τον γράφο

Εκτελέστε το μία φορά στο έργο σας αφού κατασκευάσετε έναν γράφο:

Εκτελέστε `syag <platform> install` μία φορά στο έργο σας, για παράδειγμα `syag claude install` ή `syag codex install` (ή `syag install --platform <name>`).

Αυτό γράφει ένα μικρό αρχείο ρυθμίσεων που λέει στον βοηθό σας να συμβουλεύεται τον γράφο γνώσης για ερωτήσεις σχετικά με τη βάση κώδικα, προτιμώντας οριοθετημένα ερωτήματα όπως `syag query "<question>"` αντί να διαβάζει την πλήρη αναφορά ή να κάνει grep σε ακατέργαστα αρχεία.

- **Πλατφόρμες hook** (Claude Code, Gemini CLI): ένα hook ενεργοποιείται αυτόματα πριν από κλήσεις εργαλείων τύπου αναζήτησης (και, στο Claude Code, πριν από την ανάγνωση αρχείων πηγής ένα προς ένα μέσω των εργαλείων Read/Glob) και ωθεί τον βοηθό σας προς τη διαδρομή του γράφου.
- **Πλατφόρμες αρχείων οδηγιών** (Codex, OpenCode, Cursor, κ.λπ.): μόνιμα αρχεία οδηγιών (`AGENTS.md`, `.cursor/rules/`, κ.λπ.) παρέχουν την ίδια καθοδήγηση query-first.

Το `GRAPH_REPORT.md` παραμένει διαθέσιμο για ευρύ έλεγχο αρχιτεκτονικής.

Ακριβώς ποια αρχεία γράφει κάθε πλατφόρμα (το `CODEBUDDY.md` + `PreToolUse` hooks του CodeBuddy, το `AGENTS.md` του Codex, το εγγενές plugin `.kilo` του Kilo, ο κανόνας `alwaysApply` του Cursor, κ.ο.κ.) καλύπτεται στο **[Always-on setup](../USER_GUIDE.md)**.

Για να αφαιρέσετε το syag από όλες τις πλατφόρμες ταυτόχρονα: `syag uninstall` (προσθέστε `--purge` για να διαγράψετε επίσης το `syag-out/`). Ή χρησιμοποιήστε την εντολή ανά πλατφόρμα (π.χ. `syag claude uninstall`).

### CLI skills ή οδηγίες MCP;

Οι οδηγίες που εγκαθίστανται από το `syag install` και αυτές που παρέχονται με μια σύνδεση Syag MCP περιγράφουν διαφορετικούς τρόπους ερωτήματος ενός γράφου:

| Ρύθμιση | Οδηγίες προς χρήση | Πρόσβαση ερωτημάτων |
|---|---|---|
| Τοπικό CLI και εγκατεστημένο skill βοηθού | Οι οδηγίες πλατφόρμας που γράφει το `syag install` | Εκτελέστε `syag query`, `syag path`, και `syag explain` πάνω στον τοπικό γράφο (`syag-out/` από προεπιλογή). |
| Συνδεδεμένος διακομιστής Syag MCP | Οι οδηγίες της σύνδεσης και τα εργαλεία που παραθέτει αυτός ο διακομιστής | Καλέστε τα παρατιθέμενα εργαλεία MCP πάνω στον γράφο που εξυπηρετεί αυτή η σύνδεση. Τα ονόματα και οι περιγραφές των εργαλείων προέρχονται από τον διακομιστή. |

Και οι δύο ενθαρρύνουν οριοθετημένα ερωτήματα γράφου πριν από ευρείες αναζητήσεις πηγαίου κώδικα. Επιλέξτε τις οδηγίες που ταιριάζουν με τα εργαλεία στα οποία έχει πραγματικά πρόσβαση ο βοηθός σας· κανένα από τα δύο μπλοκ δεν θεσπίζει έναν καθολικό κανόνα προτεραιότητας για τα αρχεία οδηγιών του βοηθού σας. Αν χρησιμοποιείτε και τις δύο ενσωματώσεις, προσδιορίστε ποιον γράφο ρωτά η καθεμία και επιλέξτε μια κύρια διαδρομή ερωτημάτων αντί να αντιγράψετε δύο άνευ όρων μπλοκ οδηγιών στο `AGENTS.md`.

Το `syag install` εγκαθιστά την τοπική ενσωμάτωση βοηθού· δεν δημιουργεί σύνδεση MCP. Ένας πελάτης MCP δεν χρειάζεται να εκτελεί τοπικά ερωτήματα CLI για να χρησιμοποιήσει τον συνδεδεμένο διακομιστή του. Ένας τοπικά φιλοξενούμενος διακομιστής εξακολουθεί να χρειάζεται τη δική του εγκατάσταση Syag και γράφο, ενώ μια φιλοξενούμενη σύνδεση μπορεί να εξυπηρετεί έναν γράφο που δεν υπάρχει στον κατάλογο εργασίας του πελάτη. Αν λείπουν τα αναμενόμενα εργαλεία, ελέγξτε τη σχετική εγκατάσταση CLI ή τη σύνδεση MCP αντί να αντιμετωπίζετε τις οδηγίες της άλλης ρύθμισης ως εναλλάξιμες.

---

## Συνδέστε τον πράκτορά σας μέσω MCP

Install the local MCP extra from the official source. Configure the client with the absolute path to the installed `syag-mcp` executable and `--graph /absolute/project/syag-out/graph.json`. No hosted account is required. For OpenCode 2.x, see the [release notes](https://github.com/TheHalfMoon/Syag/releases/tag/v0.1.0) and the local guide.

| Εργαλείο | Τι κάνει |
|---|---|
| `query_graph` | Κάντε μια ερώτηση σε φυσική γλώσσα και λάβετε πίσω τον σχετικό υπογράφο |
| `shortest_path` | Εντοπίστε πώς συνδέονται δύο κόμβοι |
| `get_node` / `get_neighbors` | Αναζητήστε έναν κόμβο και με τι εφάπτεται |
| `get_community` / `god_nodes` | Εντοπισμένες συστάδες και οι πιο διασυνδεδεμένοι κόμβοι |
| `get_section` | Διαβάστε μια επισημασμένη περιοχή του γράφου |
| `graph_stats` | Μέγεθος, γλώσσες και ανάλυση ακμών του γράφου |

Ο διακομιστής εκθέτει επίσης εργαλεία για pull request (`list_prs`, `get_pr_impact`, `triage_prs`) ώστε ο πράκτοράς σας να μπορεί να εξετάζει pull requests με το πλαίσιο του γράφου.

---

## Τι περιέχει η αναφορά

Το `GRAPH_REPORT.md` συνοψίζει τα πιο συνδεδεμένα στοιχεία, τα υποσυστήματα, και τις βασικές διαδρομές για ευρύ έλεγχο αρχιτεκτονικής. Πώς κατασκευάζεται ο γράφος και τι περιέχει: **[How syag works](../USER_GUIDE.md)**.

---

## Ποια αρχεία χειρίζεται: ~40 languages

Το syag αναλύει ~40 γλώσσες προγραμματισμού τοπικά με tree-sitter AST, και χαρτογραφεί έγγραφα, PDF, εικόνες, και ήχο/βίντεο μέσω ενός προαιρετικού σημασιολογικού περάσματος. Πλήρης λίστα: **[Supported inputs](../USER_GUIDE.md)**.

---

## Συνηθισμένες εντολές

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

Δείτε την [πλήρη αναφορά εντολών](#full-command-reference) παρακάτω.

---

## Αγνόηση αρχείων

Το syag τηρεί το `.gitignore` και υποστηρίζει μοτίβα `--exclude` και ένα `.syagignore` έργου. Λεπτομέρειες: **[Configuration](../USER_GUIDE.md)**.

## Διαμόρφωση έργου

Δημιουργήστε ένα `.syagrc` στη ρίζα σάρωσης για ρυθμίσεις που ανήκουν στο έργο αντί σε μία εκτέλεση. Ένα `key=value` ανά γραμμή· οι γραμμές που αρχίζουν με `#` είναι σχόλια.

**Ασαφείς επεκτάσεις.** Ορισμένες επεκτάσεις σημαίνουν διαφορετικές γλώσσες σε διαφορετικά έργα: το `.inc` είναι PHP στο pfSense, Pascal σε ένα δέντρο Delphi, SQL ή assembly αλλού· το `.h` είναι C ή C++· το `.m` είναι Objective-C ή MATLAB. Το syag πρέπει να επιλέξει μία καθολική προεπιλογή, και όταν επιλέξει λάθος το αρχείο δεν αποτυγχάνει: αναλύεται ως λάθος γλώσσα και αποδίδει μια χούφτα συμπτωματικών κόμβων, οπότε ο γράφος φαίνεται γεμάτος ενώ τα πραγματικά σύμβολα λείπουν. Δηλώστε τι σημαίνει η επέκταση στο repo σας:

```
# .syagrc
# A language name:
language.inc=php
# Or an extension syag already knows:
language.tpl=.ts
# Baked into the git hooks (see Team setup):
viz_node_limit=0
```

Η δήλωση διαπερνά την ταξινόμηση, την επιλογή εξαγωγέα, τη γραμματική και την επίλυση, τα imports, το `syag watch`, και την κρυφή μνήμη AST (ένα αρχείο που αναλύεται ξανά υπό διαφορετική γλώσσα δεν επαναχρησιμοποιεί ποτέ την παλιά καταχώρηση), και το ίδιο `.syagrc` διαβάζεται από τα `extract`, `update`, τα hooks, τον διακομιστή MCP, και το skill `/syag`. Ένα τυπογραφικό λάθος αναφέρεται μία φορά στο stderr και η σάρωση συνεχίζεται με τις προεπιλογές. Πώς αλληλεπιδρούν οι δηλώσεις με την κρυφή μνήμη, τις σταδιακές ανακατασκευές, και την επίλυση imports: **[Configuration](../USER_GUIDE.md)**.

---

## Ρύθμιση ομάδας

Κάντε commit ή μοιραστείτε τον γράφο ώστε όλη η ομάδα σας να ρωτά το ίδιο πλαίσιο, και ελέγξτε pull requests με πλαίσιο γράφου. Δείτε **[Share context with your team](../USER_GUIDE.md)** και **[Review pull requests](../USER_GUIDE.md)**.

---

## Χρήση του γράφου απευθείας

Πέρα από τον βοηθό AI σας, ρωτήστε το `graph.json` απευθείας από το CLI με `syag query`, `syag path`, και `syag explain`. Ένα όνομα που ταιριάζει με πολλούς κόμβους απορρίπτεται με τους υποψηφίους να παρατίθενται αντί να γίνεται εικασία. Τα σενάρια μπορούν να διαβάσουν το αποτέλεσμα από τον κωδικό εξόδου: `0` μια απάντηση, `3` ένα ασαφές όνομα, `4` κανένας κόμβος που να ταιριάζει. Δείτε **[Ask better graph questions](../USER_GUIDE.md)** και την **[query reference](../USER_GUIDE.md)**.

---

## Μεταβλητές περιβάλλοντος

Τα backends, τα κλειδιά API, η συμπεριφορά hook, και η ρύθμιση ελέγχονται από μεταβλητές περιβάλλοντος. Πλήρης πίνακας: **[Configuration](../USER_GUIDE.md)**.

---

## Απόρρητο

- **Αρχεία κώδικα**: επεξεργάζονται τοπικά μέσω tree-sitter. Τίποτα δεν φεύγει από το μηχάνημά σας. Ένα σώμα μόνο κώδικα δεν απαιτεί κλειδί API: το `syag extract` εκτελείται πλήρως εκτός σύνδεσης. Σε ένα μικτό repo, προσθέστε `--code-only` για να ευρετηριάσετε μόνο τον κώδικα και να παραλείψετε τα έγγραφα/PDF/εικόνες που διαφορετικά θα χρειάζονταν ένα LLM.
- **Βίντεο / ήχος**: μεταγράφονται τοπικά με faster-whisper. Τίποτα δεν φεύγει από το μηχάνημά σας.
- **Έγγραφα, PDF, εικόνες**: αποστέλλονται στον βοηθό AI σας για σημασιολογική εξαγωγή (μέσω του skill `/syag`, χρησιμοποιώντας όποιο μοντέλο εκτελεί η συνεδρία IDE σας). Το headless `syag extract` απαιτεί `GEMINI_API_KEY` / `GOOGLE_API_KEY` (Gemini), `MOONSHOT_API_KEY` (Kimi), `ANTHROPIC_API_KEY` (Claude), `OPENAI_API_KEY` (OpenAI), `DEEPSEEK_API_KEY` (DeepSeek), μια εκτελούμενη εγκατάσταση Ollama (`OLLAMA_BASE_URL`), διαπιστευτήρια AWS μέσω της τυπικής αλυσίδας παρόχων (Bedrock - δεν χρειάζεται κλειδί API, χρησιμοποιεί IAM), ή το δυαδικό CLI `claude` (Claude Code - δεν χρειάζεται κλειδί API, χρησιμοποιεί τη συνδρομή Claude σας). Η σημαία `--dedup-llm` χρησιμοποιεί το ίδιο κλειδί.
- **Τοποθεσία δεδομένων**: το `syag extract` εντοπίζει αυτόματα ποιον πάροχο να χρησιμοποιήσει με βάση το ποιο κλειδί API έχει οριστεί (προτεραιότητα: Gemini → Kimi → Claude → OpenAI → DeepSeek → Azure → Bedrock → Ollama). Για κώδικα με απαιτήσεις τοποθεσίας δεδομένων, χρησιμοποιήστε `--backend ollama` (πλήρως τοπικό) ή περάστε μια ρητή σημαία `--backend`. Το Kimi (`MOONSHOT_API_KEY`) δρομολογεί σε διακομιστές Moonshot AI στην Κίνα.
- **Χωρίς τηλεμετρία**, χωρίς παρακολούθηση χρήσης, χωρίς analytics.
- **Καταγραφή ερωτημάτων**: κάθε κλήση `syag query`, `syag path`, `syag explain`, και MCP `query_graph` καταγράφεται στο `~/.cache/syag-queries.log` σε μορφή JSON Lines (χρονοσήμανση, ερώτηση, σώμα, κόμβοι που επιστράφηκαν, διάρκεια). Οι πλήρεις αποκρίσεις υπογράφου **δεν** αποθηκεύονται από προεπιλογή. Ορίστε `SYAG_QUERY_LOG_DISABLE=1` για εξαίρεση, ή `SYAG_QUERY_LOG=/dev/null` για σίγαση χωρίς απενεργοποίηση της διαδρομής κώδικα.

---

## Αντιμετώπιση προβλημάτων

Συνηθισμένα προβλήματα εγκατάστασης και εξαγωγής και οι λύσεις τους: **[Troubleshooting](../USER_GUIDE.md)**.

---

## Full command reference

Κάθε εντολή και σημαία, με παραδείγματα: **[CLI reference](../USER_GUIDE.md)**.

---

## Reference additions

See [the full technical reference](../REFERENCE.md) for additional labeling limits, query configuration, the latest CLI options and examples. Hosted features are outside the local release. The original translated technical material is adapted from the licensed donor; native-language review is pending. The bare install command defaults to Claude Code; select your platform explicitly. Set SYAG_BACKEND=none for deterministic code-only use, because a backend can be auto-detected. Prefer the local guide for the current tested workflow.
