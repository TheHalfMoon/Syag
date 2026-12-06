# Syag — Mulai cepat

Syag mengubah kode sumber dan dokumen lokal menjadi graf pengetahuan yang dapat ditelusuri oleh pengembang dan asisten pemrograman.

## Instalasi

Instal Git dan uv. Paket belum diterbitkan di PyPI; gunakan sumber resmi.

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"
syag --help
~~~

## Analisis lokal

Di folder proyek, atur backend ke none. Analisis kode tidak membutuhkan model atau API berbayar.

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

## Pencarian dan integrasi

Ganti nama fungsi dengan nama dalam proyek Anda dan pilih hanya integrasi yang diperlukan. Periksa hasilnya.

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## Informasi lanjutan

Ollama lokal dapat dikonfigurasi untuk dokumen. Panduan lengkap mencakup MCP, ekspor, pembaruan, dan privasi. Situs web dan layanan terkelola belum termasuk.

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)

---

## Apa yang dilakukannya

Apa yang Anda dapatkan langsung dari awal:

| Kemampuan | Apa yang Anda dapatkan |
|---|---|
| **Komponen yang paling banyak terhubung** | Konsep yang dilalui oleh segalanya — hub dari graf (juga disebut *god nodes*) |
| **Subsistem** | Graf yang dibagi menjadi kelompok-kelompok yang kohesif (Leiden *komunitas*), masing-masing dengan label tanpa LLM |
| **Cross-file links** | `calls` / `imports` / `inherits` / `mixes_in` diselesaikan lintas berkas di ~40 bahasa melalui tree-sitter AST |
| **Query, path, explain** | Ajukan pertanyaan, telusuri jalur antara dua hal, atau jelaskan satu konsep, semuanya terhadap `graph.json` |
| **Rationale + doc refs** | Komentar `# NOTE:` / `# WHY:` dan kutipan ADR/RFC menjadi node kelas satu yang tertaut ke kode |
| **Beyond code** | Dokumen, PDF, gambar, dan video/audio semuanya dipetakan ke graf yang sama |
| **Local-first** | Kode diurai secara lokal dengan tree-sitter (tanpa LLM, tidak ada yang keluar dari mesin Anda); hanya tahap semantik atas dokumen/media yang memanggil backend, dan hanya jika Anda mengonfigurasi satu |

---

## Kapan harus menggunakan Syag

Gunakan graf ketika Anda perlu memahami sebuah codebase, bukan hanya membacanya:

| Situasi | Apa yang harus ditanyakan ke Syag |
|---|---|
| Bergabung dengan proyek yang tidak dikenal | "Jelaskan bagaimana komponen utama terhubung." |
| Mengubah komponen bersama | "Telusuri callers dan dependencies-nya." |
| Menyelidiki sebuah bug | "Tunjukkan jalur antara endpoint ini dan storage." |
| Meninjau kembali pekerjaan sebelumnya | "Temukan design decisions dan catatan yang relevan." |

---

## Prasyarat

| Persyaratan | Minimum | Periksa | Instal |
|---|---|---|---|
| Python | 3.11.5–3.14 | `python --version` | [python.org](https://www.python.org/downloads/) |
| uv *(disarankan)* | apa saja | `uv --version` | `curl -LsSf https://astral.sh/uv/install.sh \| sh` |
| pipx *(alternatif)* | apa saja | `pipx --version` | `pip install pipx` |

**Instal cepat macOS (Homebrew):**
```bash
brew install python@3.12 uv
```

**Instal cepat Windows:**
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

Kemudian jalankan `syag install` sekali. Ia mendeteksi asisten mana yang Anda jalankan dan mendaftarkan skill, jadi tidak ada penyiapan per asisten. Buka asisten AI Anda dan ketik `/syag .`

Untuk menginstal skill asisten ke repositori saat ini alih-alih ke profil pengguna
Anda, tambahkan `--project`:

```bash
syag install --project
syag install --project --platform codex
```

Instalasi dengan cakupan proyek menulis di bawah direktori saat ini, misalnya
`.claude/skills/syag/SKILL.md` atau `.agents/skills/syag/SKILL.md` (plus sebuah
sidecar `references/` yang dimuat skill sesuai kebutuhan), dan
mencetak petunjuk `git add` untuk berkas yang dapat di-commit.
Perintah per platform yang mendukung instalasi dengan cakupan proyek menerima flag yang sama,
misalnya `syag claude install --project` atau `syag codex install --project`.

> [!TIP]
> Mengalami `command not found`, masalah `pip`-di-Mac/Windows, kutipan PowerShell, penggunaan `uvx`, keanehan PATH git-hook, atau strict mode? Lihat **[Installation](../USER_GUIDE.md)** dan **[Troubleshooting](../USER_GUIDE.md)**.

<details>
<summary><b>Pilih platform Anda</b> (20+ asisten, klik untuk memperluas)</summary>

| Platform | Install command |
|----------|----------------|
| Claude Code (Linux/Mac) | `syag install` |
| Claude Code (Windows) | `syag install` (auto-detected) or `syag install --platform windows` |
| CodeBuddy | `syag install --platform codebuddy` |
| Codex | `syag install --platform codex` (panggil dengan `$syag`) |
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

Pengguna Codex juga memerlukan `multi_agent = true` di bawah `[features]` dalam `~/.codex/config.toml` untuk ekstraksi paralel. CodeBuddy menggunakan mekanisme Agent tool dan PreToolUse hook yang sama seperti Claude Code. Factory Droid menggunakan tool `Task` untuk pengiriman subagent paralel. OpenClaw dan Aider menggunakan ekstraksi berurutan (dukungan agen paralel masih awal di platform tersebut). Trae menggunakan Agent tool untuk pengiriman subagent paralel dan **tidak** mendukung `PreToolUse` hooks, jadi AGENTS.md adalah mekanisme yang selalu aktif.

`--platform agents` (alias `--platform skills`) menargetkan lokasi [Agent-Skills](https://github.com/anthropics/skills) cross-framework generik: lokasi user-global `~/.agents/skills/` sesuai spesifikasi (dibaca oleh `npx skills` dan framework yang patuh spesifikasi) untuk instalasi global, dan `./.agents/skills/` untuk instalasi proyek (`--project`). Perintah `syag install` polos tetap single-platform (Claude Code) secara desain: gunakan platform bernama `agents` ketika Anda ingin skill dapat ditemukan oleh framework apa pun yang membaca `.agents/skills`.

Pi tidak memiliki hook `PreToolUse`, jadi `syag pi guard install` mendaftarkan ekstensi Pi native (melalui `pi install <package directory>` milik Pi sendiri) yang menjalankan `syag hook-guard` yang terpasang sebelum pemanggilan `read`, `grep`, `find`, dan `bash` bergaya pencarian milik Pi. Keputusan graf fresh/stale dan penolakan pembacaan terindeks sekali-per-sesi `SYAG_HOOK_STRICT=1` berasal dari kebijakan yang sama, jadi Pi menyamai perilaku hook Claude Code; panduan tiba sebagai pesan steering `<system-reminder source="syag">`. Ia membutuhkan Pi 0.58.4 atau yang lebih baru: versi sebelumnya membiarkan pesan steering melewati sisa batch pemanggilan tool paralel. Paket ini dikirim di dalam instalasi Syag, jadi instal Syag secara persisten (`uv tool install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` atau `pipx install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"`, bukan `uvx`), mulai ulang Pi setelah menginstal atau memutakhirkan, dan hapus dengan `syag pi guard uninstall`. Hanya target berkas lokal yang diperiksa; hook membutuhkan `syag` di entri `PATH` absolut di luar proyek, dibatasi pada pemanggilan dua detik, 256 KiB-masuk/64 KiB-keluar, dan fails open. Paket yang sama juga dimuat di [Oh My Pi](https://github.com/can1357/oh-my-pi): `omp plugin install "$(syag pi guard path)"`. Path yang terdaftar berisi versi Python dan venv, jadi jalankan ulang `syag pi guard install` setelah mengubah salah satunya, dan hapus entri lama dengan `pi remove <old path>`.

> Codex menggunakan `$syag` alih-alih `/syag`.

</details>

<details>
<summary><b>Ekstra opsional</b> (instal hanya yang Anda butuhkan)</summary>

| Extra | Apa yang ditambahkan | Install |
|---|---|---|
| `pdf` | Ekstraksi PDF | `uv tool install "syag[pdf] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `office` | Dukungan `.docx` dan `.xlsx` | `uv tool install "syag[office] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `google` | Rendering Google Sheets | `uv tool install "syag[google] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `video` | Transkripsi video/audio (faster-whisper + yt-dlp) | `uv tool install "syag[video] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `mcp` | Server MCP stdio | `uv tool install "syag[mcp] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `neo4j` | Dukungan push Neo4j | `uv tool install "syag[neo4j] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `falkordb` | Dukungan push FalkorDB | `uv tool install "syag[falkordb] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `svg` | Ekspor graf SVG | `uv tool install "syag[svg] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `leiden` | Deteksi komunitas Leiden (graspologic di Python < 3.13; backend native di 3.13+) | `uv tool install "syag[leiden] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `ollama` | Inferensi lokal Ollama | `uv tool install "syag[ollama] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `openai` | OpenAI / API yang kompatibel dengan OpenAI | `uv tool install "syag[openai] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `gemini` | Google Gemini API | `uv tool install "syag[gemini] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `anthropic` | Anthropic Claude API (`--backend claude`, menggunakan `ANTHROPIC_API_KEY`) | `uv tool install "syag[anthropic] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `bedrock` | AWS Bedrock (menggunakan IAM, tanpa API key) | `uv tool install "syag[bedrock] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `azure` | Azure OpenAI Service (`--backend azure`, menggunakan `AZURE_OPENAI_API_KEY` + `AZURE_OPENAI_ENDPOINT`) | `uv tool install "syag[openai] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `sql` | Ekstraksi schema SQL | `uv tool install "syag[sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `postgres` | Introspeksi PostgreSQL langsung (`--postgres DSN`) | `uv tool install "syag[postgres] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `dm` | Ekstraksi AST BYOND DreamMaker `.dm`/`.dme` (mungkin perlu compiler C + `python3-dev` jika tidak ada wheel yang cocok dengan platform Anda) | `uv tool install "syag[dm] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `terraform` | Ekstraksi AST Terraform / HCL `.tf`/`.tfvars`/`.hcl` | `uv tool install "syag[terraform] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `pascal` | Ekstraksi AST Pascal / Delphi `.pas`/`.dpr`/`.dpk`/`.inc` (edge `calls`/`inherits` lebih akurat; mundur ke ekstraktor regex bila tidak ada) | `uv tool install "syag[pascal] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `ocaml` | Ekstraksi AST OCaml `.ml`/`.mli` | `uv tool install "syag[ocaml] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `commonlisp` | Ekstraksi AST Common Lisp `.lisp`/`.cl`/`.lsp`/`.asd` | `uv tool install "syag[commonlisp] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `robot` | Ekstraksi Robot Framework `.robot`/`.resource` (suites, test cases, keywords, edge keyword-call dan resource/library import) | `uv tool install "syag[robot] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `chinese` | Segmentasi query bahasa Mandarin (jieba) | `uv tool install "syag[chinese] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `all` | Semua yang di atas | `uv tool install "syag[all] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |

</details>

---

## Buat asisten Anda selalu menggunakan graf

Jalankan ini sekali di proyek Anda setelah membangun graf:

Jalankan `syag <platform> install` sekali di proyek Anda, misalnya `syag claude install` atau `syag codex install` (atau `syag install --platform <name>`).

Ini menulis berkas konfigurasi kecil yang memberi tahu asisten Anda untuk berkonsultasi dengan knowledge graph untuk pertanyaan tentang codebase, lebih memilih query yang dibatasi cakupannya seperti `syag query "<question>"` daripada membaca seluruh laporan atau grep berkas mentah.

- **Platform hook** (Claude Code, Gemini CLI): sebuah hook otomatis aktif sebelum pemanggilan tool bergaya pencarian (dan, di Claude Code, sebelum membaca berkas sumber satu per satu melalui tool Read/Glob) dan mengarahkan asisten Anda ke jalur graf.
- **Platform berkas instruksi** (Codex, OpenCode, Cursor, dll.): berkas instruksi persisten (`AGENTS.md`, `.cursor/rules/`, dll.) memberikan panduan query-first yang sama.

`GRAPH_REPORT.md` tetap tersedia untuk tinjauan arsitektur secara luas.

Berkas apa yang persisnya ditulis setiap platform (`CODEBUDDY.md` + `PreToolUse` hooks milik CodeBuddy, `AGENTS.md` milik Codex, plugin `.kilo` native milik Kilo, aturan `alwaysApply` milik Cursor, dan seterusnya) dibahas di **[Always-on setup](../USER_GUIDE.md)**.

Untuk menghapus syag dari semua platform sekaligus: `syag uninstall` (tambahkan `--purge` untuk juga menghapus `syag-out/`). Atau gunakan perintah per platform (mis. `syag claude uninstall`).

### CLI skills atau instruksi MCP?

Instruksi yang dipasang oleh `syag install` dan instruksi yang disuplai dengan koneksi Syag MCP menjelaskan cara yang berbeda untuk meng-query sebuah graf:

| Penyiapan | Panduan yang digunakan | Akses query |
|---|---|---|
| CLI lokal dan skill asisten yang terpasang | Instruksi platform yang ditulis oleh `syag install` | Jalankan `syag query`, `syag path`, dan `syag explain` terhadap graf lokal (`syag-out/` secara default). |
| Server MCP Syag yang terhubung | Instruksi koneksi dan tool yang didaftarkan oleh server tersebut | Panggil tool MCP yang terdaftar terhadap graf yang dilayani oleh koneksi tersebut. Nama dan deskripsi tool berasal dari server. |

Keduanya mendorong query graf yang dibatasi cakupannya sebelum pencarian sumber yang luas. Pilih instruksi yang sesuai dengan tool yang benar-benar dapat diakses asisten Anda; tidak ada blok yang menetapkan aturan prioritas universal untuk berkas instruksi asisten Anda. Jika Anda menggunakan kedua integrasi, identifikasi graf mana yang di-query masing-masing dan pilih satu jalur query utama alih-alih menyalin dua blok instruksi tanpa syarat ke dalam `AGENTS.md`.

`syag install` memasang integrasi asisten lokal; ia tidak membangun koneksi MCP. Klien MCP tidak perlu menjalankan query CLI lokal untuk menggunakan server yang terhubung dengannya. Server yang di-host secara lokal tetap memerlukan instalasi dan graf Syag-nya sendiri, sementara koneksi yang di-host mungkin melayani graf yang tidak ada di direktori kerja klien. Jika tool yang diharapkan tidak ada, periksa instalasi CLI atau koneksi MCP yang relevan alih-alih memperlakukan instruksi penyiapan yang lain sebagai dapat dipertukarkan.

---

## Hubungkan agen Anda melalui MCP

Install the local MCP extra from the official source. Configure the client with the absolute path to the installed `syag-mcp` executable and `--graph /absolute/project/syag-out/graph.json`. No hosted account is required. For OpenCode 2.x, see the [release notes](https://github.com/TheHalfMoon/Syag/releases/tag/v0.1.0) and the local guide.

| Tool | Apa yang dilakukannya |
|---|---|
| `query_graph` | Ajukan pertanyaan dalam bahasa biasa, dapatkan kembali subgraf yang relevan |
| `shortest_path` | Telusuri bagaimana dua node terhubung |
| `get_node` / `get_neighbors` | Cari sebuah node dan apa yang bersinggungan dengannya |
| `get_community` / `god_nodes` | Klaster yang terdeteksi dan hub yang paling banyak terhubung |
| `get_section` | Baca sebuah region graf yang berlabel |
| `graph_stats` | Ukuran, bahasa, dan rincian edge dari graf |

Server juga mengekspos tooling PR (`list_prs`, `get_pr_impact`, `triage_prs`) sehingga agen Anda dapat meninjau pull request dengan konteks graf.

---

## Apa yang ada di laporan

`GRAPH_REPORT.md` merangkum komponen yang paling banyak terhubung, subsistem, dan jalur utama untuk tinjauan arsitektur secara luas. Bagaimana graf dibangun dan apa isinya: **[How syag works](../USER_GUIDE.md)**.

---

## Berkas apa yang ditanganinya: ~40 bahasa

syag mengurai ~40 bahasa pemrograman secara lokal dengan tree-sitter AST, dan memetakan dokumen, PDF, gambar, dan audio/video melalui tahap semantik opsional. Daftar lengkap: **[Supported inputs](../USER_GUIDE.md)**.

---

## Perintah umum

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

Lihat [referensi perintah lengkap](#full-command-reference) di bawah.

---

## Mengabaikan berkas

syag menghormati `.gitignore` dan mendukung pola `--exclude` serta berkas `.syagignore` proyek. Detail: **[Configuration](../USER_GUIDE.md)**.

## Konfigurasi proyek

Buat sebuah `.syagrc` di root pemindaian untuk pengaturan yang menjadi milik proyek alih-alih satu kali jalan. Satu `key=value` per baris; baris yang diawali `#` adalah komentar.

**Ekstensi ambigu.** Beberapa ekstensi berarti bahasa yang berbeda di proyek yang berbeda: `.inc` adalah PHP di pfSense, Pascal di pohon Delphi, SQL atau assembly di tempat lain; `.h` adalah C atau C++; `.m` adalah Objective-C atau MATLAB. syag harus memilih satu default global, dan ketika ia memilih yang salah berkas tidak gagal: ia diurai sebagai bahasa yang salah dan menghasilkan beberapa node insidental, sehingga graf tampak terisi padahal simbol yang sebenarnya hilang. Deklarasikan apa arti ekstensi itu di repo Anda:

```
# .syagrc
# A language name:
language.inc=php
# Or an extension syag already knows:
language.tpl=.ts
# Baked into the git hooks (see Team setup):
viz_node_limit=0
```

Deklarasi ini mengalir melalui klasifikasi, pemilihan ekstraktor, grammar dan resolusi, imports, `syag watch`, dan cache AST (berkas yang diurai ulang dengan bahasa yang berbeda tidak pernah menggunakan kembali entri lama), dan `.syagrc` yang sama dibaca oleh `extract`, `update`, hooks, server MCP, dan skill `/syag`. Kesalahan ketik dilaporkan sekali di stderr dan pemindaian berlanjut dengan default. Bagaimana deklarasi berinteraksi dengan caching, pembangunan ulang inkremental, dan resolusi impor: **[Configuration](../USER_GUIDE.md)**.

---

## Penyiapan tim

Commit atau bagikan graf agar seluruh tim Anda meng-query konteks yang sama, dan tinjau pull request dengan konteks graf. Lihat **[Share context with your team](../USER_GUIDE.md)** dan **[Review pull requests](../USER_GUIDE.md)**.

---

## Menggunakan graf secara langsung

Di luar asisten AI Anda, query `graph.json` langsung dari CLI dengan `syag query`, `syag path`, dan `syag explain`. Nama yang cocok dengan beberapa node akan ditolak dengan kandidatnya didaftarkan alih-alih ditebak. Skrip dapat membaca hasilnya dari exit code: `0` sebuah jawaban, `3` nama yang ambigu, `4` tidak ada node yang cocok. Lihat **[Ask better graph questions](../USER_GUIDE.md)** dan **[query reference](../USER_GUIDE.md)**.

---

## Variabel lingkungan

Backend, API key, perilaku hook, dan penyetelan dikendalikan oleh variabel lingkungan. Tabel lengkap: **[Configuration](../USER_GUIDE.md)**.

---

## Privasi

- **Berkas kode**: diproses secara lokal melalui tree-sitter. Tidak ada yang keluar dari mesin Anda. Corpus yang hanya berisi kode tidak memerlukan API key: `syag extract` berjalan sepenuhnya offline. Pada repo campuran, tambahkan `--code-only` untuk mengindeks hanya kode dan melewati dokumen/PDF/gambar yang jika tidak akan memerlukan LLM.
- **Video / audio**: ditranskripsikan secara lokal dengan faster-whisper. Tidak ada yang keluar dari mesin Anda.
- **Dokumen, PDF, gambar**: dikirim ke asisten AI Anda untuk ekstraksi semantik (melalui skill `/syag`, menggunakan model apa pun yang dijalankan sesi IDE Anda). `syag extract` headless memerlukan `GEMINI_API_KEY` / `GOOGLE_API_KEY` (Gemini), `MOONSHOT_API_KEY` (Kimi), `ANTHROPIC_API_KEY` (Claude), `OPENAI_API_KEY` (OpenAI), `DEEPSEEK_API_KEY` (DeepSeek), instance Ollama yang berjalan (`OLLAMA_BASE_URL`), kredensial AWS melalui provider chain standar (Bedrock - tidak perlu API key, menggunakan IAM), atau binary CLI `claude` (Claude Code - tidak perlu API key, menggunakan langganan Claude Anda). Flag `--dedup-llm` menggunakan key yang sama.
- **Data residency**: `syag extract` otomatis mendeteksi provider mana yang digunakan berdasarkan API key mana yang disetel (prioritas: Gemini → Kimi → Claude → OpenAI → DeepSeek → Azure → Bedrock → Ollama). Untuk kode dengan persyaratan data-residency, gunakan `--backend ollama` (sepenuhnya lokal) atau berikan flag `--backend` eksplisit. Kimi (`MOONSHOT_API_KEY`) merutekan ke server Moonshot AI di Tiongkok.
- **Tanpa telemetri**, tanpa pelacakan penggunaan, tanpa analitik.
- **Pencatatan query**: setiap pemanggilan `syag query`, `syag path`, `syag explain`, dan MCP `query_graph` dicatat ke `~/.cache/syag-queries.log` dalam format JSON Lines (timestamp, pertanyaan, corpus, node yang dikembalikan, durasi). Respons subgraf lengkap **tidak** disimpan secara default. Setel `SYAG_QUERY_LOG_DISABLE=1` untuk menonaktifkan, atau `SYAG_QUERY_LOG=/dev/null` untuk membungkam tanpa menonaktifkan jalur kode.

---

## Troubleshooting

Masalah instalasi dan ekstraksi umum beserta perbaikannya: **[Troubleshooting](../USER_GUIDE.md)**.

---

## Referensi perintah lengkap

Setiap perintah dan flag, dengan contoh: **[CLI reference](../USER_GUIDE.md)**.

---

## Reference additions

See [the full technical reference](../REFERENCE.md) for additional labeling limits, query configuration, the latest CLI options and examples. Hosted features are outside the local release. The original translated technical material is adapted from the licensed donor; native-language review is pending. The bare install command defaults to Claude Code; select your platform explicitly. Set SYAG_BACKEND=none for deterministic code-only use, because a backend can be auto-detected. Prefer the local guide for the current tested workflow.
