# Syag — Hızlı başlangıç

Syag, yerel kaynak kodu ve belgeleri geliştiriciler ve kodlama asistanları için sorgulanabilir bir bilgi grafiğine dönüştürür.

## Kurulum

Git ve uv kurun. Paket henüz PyPI'da yayımlanmadı; resmi kaynağı kullanın.

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"
syag --help
~~~

## Yerel analiz

Proje klasöründe backend değerini none olarak ayarlayın. Kod analizi için model veya ücretli API gerekmez.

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

## Arama ve entegrasyon

Fonksiyon adlarını projenizdekilerle değiştirin ve yalnızca gerekli entegrasyonu seçin. Sonuçları doğrulayın.

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## Daha fazla bilgi

Belgeler için yerel Ollama yapılandırılabilir. Tam kılavuz MCP, dışa aktarma, güncelleme ve gizliliği kapsar. Web sitesi ve barındırılan hizmet henüz dahil değildir.

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)

---

## Ne yapar

Kutudan çıktığı haliyle elde ettikleriniz:

| Yetenek | Elde ettikleriniz |
|---|---|
| **En çok bağlantılı bileşenler** | Her şeyin üzerinden aktığı kavramlar — grafiğin hub'ları (ayrıca *god nodes* olarak da bilinir) |
| **Alt sistemler** | Grafiğin uyumlu gruplara ayrılmış hali (Leiden *toplulukları*), her biri LLM gerektirmeyen bir etiketle |
| **Dosyalar arası bağlantılar** | `calls` / `imports` / `inherits` / `mixes_in`, tree-sitter AST aracılığıyla ~40 dilde çözümlenir |
| **Sorgula, yol, açıkla** | Bir soru sorun, iki şey arasındaki yolu izleyin veya tek bir kavramı açıklayın; tümü `graph.json` üzerinde |
| **Gerekçe + belge atıfları** | `# NOTE:` / `# WHY:` yorumları ve ADR/RFC atıfları, koda bağlı birinci sınıf düğümler haline gelir |
| **Kodun ötesinde** | Belgeler, PDF'ler, görseller ve video/ses hepsi aynı grafiğe eşlenir |
| **Önce yerel** | Kod yerel olarak tree-sitter ile ayrıştırılır (LLM yok, hiçbir şey makinenizden çıkmaz); yalnızca belgeler/medya üzerindeki anlamsal geçiş bir arka uca çağrı yapar ve yalnızca bir tane yapılandırırsanız |

---

## Syag'a ne zaman başvurmalı

Bir kod tabanını yalnızca baştan sona okumak değil, anlamak istediğinizde grafiğe başvurun:

| Durum | Syag'a ne sorulmalı |
|---|---|
| Tanımadık bir projeye katılmak | "Ana bileşenlerin nasıl bağlandığını açıklayın." |
| Paylaşılan bir bileşeni değiştirmek | "Onu çağıranları ve bağımlılıklarını izleyin." |
| Bir hatayı araştırmak | "Bu uç nokta ile depolama arasındaki yolu gösterin." |
| Önceki işe geri dönmek | "İlgili tasarım kararlarını ve notları bulun." |

---

## Ön koşullar

| Gereksinim | Minimum | Kontrol | Kurulum |
|---|---|---|---|
| Python | 3.11.5–3.14 | `python --version` | [python.org](https://www.python.org/downloads/) |
| uv *(önerilir)* | herhangi | `uv --version` | `curl -LsSf https://astral.sh/uv/install.sh \| sh` |
| pipx *(alternatif)* | herhangi | `pipx --version` | `pip install pipx` |

**macOS hızlı kurulum (Homebrew):**
```bash
brew install python@3.12 uv
```

**Windows hızlı kurulum:**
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

Ardından bir kez `syag install` çalıştırın. Hangi asistanı çalıştırdığınızı algılar ve beceriyi kaydeder, böylece asistan başına kurulum gerekmez. Yapay zeka asistanınızı açın ve `/syag .` yazın

Beceriyi kullanıcı profiliniz yerine mevcut depoya kurmak için
`--project` ekleyin:

```bash
syag install --project
syag install --project --platform codex
```

Proje kapsamlı kurulumlar mevcut dizinin altına yazar, örneğin
`.claude/skills/syag/SKILL.md` veya `.agents/skills/syag/SKILL.md` (artı
becerinin talep üzerine yüklediği bir `references/` yan dosyası) ve
işlenebilecek dosyalar için bir `git add` ipucu yazdırır.
Proje kapsamlı kurulumları destekleyen platform bazlı komutlar aynı bayrağı kabul eder,
örneğin `syag claude install --project` veya `syag codex install --project`.

> [!TIP]
> `command not found`, Mac/Windows'ta bir `pip` sorunu, PowerShell tırnak işareti, `uvx` kullanımı, git-hook PATH tuhaflıkları veya katı moda mı takıldınız? Bkz. **[Kurulum](../USER_GUIDE.md)** ve **[Sorun giderme](../USER_GUIDE.md)**.

<details>
<summary><b>Platformunuzu seçin</b> (20'den fazla asistan, genişletmek için tıklayın)</summary>

| Platform | Kurulum komutu |
|----------|----------------|
| Claude Code (Linux/Mac) | `syag install` |
| Claude Code (Windows) | `syag install` (auto-detected) or `syag install --platform windows` |
| CodeBuddy | `syag install --platform codebuddy` |
| Codex | `syag install --platform codex` (`$syag` ile çağırın) |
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

Codex kullanıcılarının paralel çıkarım için `~/.codex/config.toml` içinde `[features]` altında `multi_agent = true` ayarına da ihtiyacı vardır. CodeBuddy, Claude Code ile aynı Agent aracını ve PreToolUse hook mekanizmasını kullanır. Factory Droid, paralel alt ajan gönderimi için `Task` aracını kullanır. OpenClaw ve Aider sıralı çıkarım kullanır (paralel ajan desteği bu platformlarda hâlâ erken aşamadadır). Trae, paralel alt ajan gönderimi için Agent aracını kullanır ve `PreToolUse` hook'larını **desteklemez**, bu nedenle AGENTS.md daima açık mekanizmadır.

`--platform agents` (takma ad `--platform skills`), genel çerçeveler arası [Agent-Skills](https://github.com/anthropics/skills) konumlarını hedefler: küresel bir kurulum için spesifikasyonun kullanıcı genelindeki `~/.agents/skills/` (`npx skills` ve spesifikasyona uyumlu çerçeveler tarafından okunur) ve bir proje (`--project`) kurulumu için `./.agents/skills/`. Çıplak `syag install`, tasarım gereği tek platformlu (Claude Code) kalır: becerinin `.agents/skills` okuyan herhangi bir çerçeve tarafından keşfedilebilir olmasını istediğinizde adlandırılmış `agents` platformunu kullanın.

Pi'nin `PreToolUse` hook'u yoktur, bu nedenle `syag pi guard install`, Pi'nin `read`, `grep`, `find` ve arama tarzı `bash` çağrılarından önce kurulu `syag hook-guard`'ı çalıştıran yerel bir Pi uzantısını (Pi'nin kendi `pi install <package directory>` komutuyla) kaydeder. Taze/bayat grafik kararları ve `SYAG_HOOK_STRICT=1` oturum başına bir kez dizinlenmiş-okuma reddi aynı politikadan gelir, böylece Pi, Claude Code'un hook davranışıyla eşleşir; rehberlik bir `<system-reminder source="syag">` yönlendirme mesajı olarak gelir. Pi 0.58.4 veya daha yenisini gerektirir: daha eski sürümler, bir yönlendirme mesajının paralel bir araç-çağrısı yığınının geri kalanını atlamasına izin verir. Paket, Syag kurulumunun içinde gelir, bu nedenle Syag'ı kalıcı olarak kurun (`uv tool install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` veya `pipx install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"`, `uvx` değil), kurulumdan veya yükseltmeden sonra Pi'yi yeniden başlatın ve `syag pi guard uninstall` ile kaldırın. Yalnızca yerel dosya hedefleri incelenir; hook, proje dışındaki mutlak bir `PATH` girişinde `syag` gerektirir, iki saniyelik, 256 KiB giriş/64 KiB çıkış bir çağrıyla sınırlıdır ve açık kalır (fails open). Aynı paket [Oh My Pi](https://github.com/can1357/oh-my-pi) içinde de yüklenir: `omp plugin install "$(syag pi guard path)"`. Kayıtlı yol, Python sürümünü ve venv'i içerir, bu nedenle her ikisini de değiştirdikten sonra `syag pi guard install`'ı yeniden çalıştırın ve eski girişi `pi remove <old path>` ile kaldırın.

> Codex, `/syag` yerine `$syag` kullanır.

</details>

<details>
<summary><b>İsteğe bağlı ekstralar</b> (yalnızca ihtiyacınız olanı kurun)</summary>

| Ekstra | Ne ekler | Kurulum |
|---|---|---|
| `pdf` | PDF çıkarımı | `uv tool install "syag[pdf] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `office` | `.docx` ve `.xlsx` desteği | `uv tool install "syag[office] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `google` | Google Sheets işleme | `uv tool install "syag[google] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `video` | Video/ses transkripsiyonu (faster-whisper + yt-dlp) | `uv tool install "syag[video] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `mcp` | MCP stdio sunucusu | `uv tool install "syag[mcp] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `neo4j` | Neo4j gönderim desteği | `uv tool install "syag[neo4j] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `falkordb` | FalkorDB gönderim desteği | `uv tool install "syag[falkordb] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `svg` | SVG grafik dışa aktarımı | `uv tool install "syag[svg] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `leiden` | Leiden topluluk tespiti (Python < 3.13'te graspologic; 3.13+ üzerinde yerel arka uç) | `uv tool install "syag[leiden] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `ollama` | Ollama yerel çıkarım | `uv tool install "syag[ollama] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `openai` | OpenAI / OpenAI uyumlu API'ler | `uv tool install "syag[openai] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `gemini` | Google Gemini API | `uv tool install "syag[gemini] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `anthropic` | Anthropic Claude API (`--backend claude`, `ANTHROPIC_API_KEY` kullanır) | `uv tool install "syag[anthropic] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `bedrock` | AWS Bedrock (IAM kullanır, API anahtarı yok) | `uv tool install "syag[bedrock] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `azure` | Azure OpenAI Service (`--backend azure`, `AZURE_OPENAI_API_KEY` + `AZURE_OPENAI_ENDPOINT` kullanır) | `uv tool install "syag[openai] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `sql` | SQL şema çıkarımı | `uv tool install "syag[sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `postgres` | Canlı PostgreSQL iç gözlemi (`--postgres DSN`) | `uv tool install "syag[postgres] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `dm` | BYOND DreamMaker `.dm`/`.dme` AST çıkarımı (platformunuza uygun bir wheel yoksa bir C derleyici + `python3-dev` gerekebilir) | `uv tool install "syag[dm] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `terraform` | Terraform / HCL `.tf`/`.tfvars`/`.hcl` AST çıkarımı | `uv tool install "syag[terraform] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `pascal` | Pascal / Delphi `.pas`/`.dpr`/`.dpk`/`.inc` AST çıkarımı (daha doğru `calls`/`inherits` kenarları; yoksa bir regex çıkarıcıya geri döner) | `uv tool install "syag[pascal] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `ocaml` | OCaml `.ml`/`.mli` AST çıkarımı | `uv tool install "syag[ocaml] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `commonlisp` | Common Lisp `.lisp`/`.cl`/`.lsp`/`.asd` AST çıkarımı | `uv tool install "syag[commonlisp] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `robot` | Robot Framework `.robot`/`.resource` çıkarımı (suitelar, test durumları, anahtar kelimeler, anahtar-kelime çağrısı ve resource/library içe aktarım kenarları) | `uv tool install "syag[robot] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `chinese` | Çince sorgu bölütleme (jieba) | `uv tool install "syag[chinese] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |
| `all` | Yukarıdakilerin tümü | `uv tool install "syag[all] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` |

</details>

---

## Asistanınızın grafiği her zaman kullanmasını sağlayın

Bir grafik oluşturduktan sonra bunu projenizde bir kez çalıştırın:

Projenizde bir kez `syag <platform> install` çalıştırın, örneğin `syag claude install` veya `syag codex install` (ya da `syag install --platform <name>`).

Bu, asistanınıza kod tabanı soruları için bilgi grafiğine başvurmasını ve tam raporu okumak ya da ham dosyalarda grep yapmak yerine `syag query "<question>"` gibi kapsamlı sorguları tercih etmesini söyleyen küçük bir yapılandırma dosyası yazar.

- **Hook platformları** (Claude Code, Gemini CLI): bir hook, arama tarzı araç çağrılarından önce (ve Claude Code'da, kaynak dosyaları Read/Glob araçlarıyla tek tek okumadan önce) otomatik olarak tetiklenir ve asistanınızı grafik yoluna yönlendirir.
- **Talimat-dosyası platformları** (Codex, OpenCode, Cursor vb.): kalıcı talimat dosyaları (`AGENTS.md`, `.cursor/rules/` vb.) aynı önce-sorgula rehberliğini sağlar.

`GRAPH_REPORT.md` geniş mimari inceleme için hâlâ kullanılabilir.

Her platformun tam olarak hangi dosyaları yazdığı (CodeBuddy'nin `CODEBUDDY.md` + `PreToolUse` hook'ları, Codex'in `AGENTS.md`'si, Kilo'nun yerel `.kilo` eklentisi, Cursor'un `alwaysApply` kuralı vb.) şurada ele alınır: **[Daima açık kurulum](../USER_GUIDE.md)**.

syag'ı tüm platformlardan aynı anda kaldırmak için: `syag uninstall` (`syag-out/` dizinini de silmek için `--purge` ekleyin). Veya platform bazlı komutu kullanın (ör. `syag claude uninstall`).

### CLI becerileri mi yoksa MCP talimatları mı?

`syag install` tarafından kurulan talimatlar ve bir Syag MCP bağlantısıyla sağlananlar, bir grafiği sorgulamanın farklı yollarını açıklar:

| Kurulum | Kullanılacak rehberlik | Sorgu erişimi |
|---|---|---|
| Yerel CLI ve kurulu asistan becerisi | `syag install` tarafından yazılan platform talimatları | Yerel grafiğe (varsayılan olarak `syag-out/`) karşı `syag query`, `syag path` ve `syag explain` çalıştırın. |
| Bağlı Syag MCP sunucusu | Bağlantının talimatları ve o sunucunun listelediği araçlar | O bağlantının sunduğu grafiğe karşı listelenen MCP araçlarını çağırın. Araç adları ve açıklamaları sunucudan gelir. |

Her ikisi de geniş kaynak aramalarından önce kapsamlı grafik sorgularını teşvik eder. Asistanınızın gerçekten erişebildiği araçlara uyan talimatları seçin; hiçbir blok, asistanınızın talimat dosyaları için evrensel bir öncelik kuralı belirlemez. Her iki entegrasyonu da kullanıyorsanız, her birinin hangi grafiği sorguladığını belirleyin ve `AGENTS.md` içine iki koşulsuz talimat bloğu kopyalamak yerine bir birincil sorgu yolu seçin.

`syag install`, yerel asistan entegrasyonunu kurar; bir MCP bağlantısı kurmaz. Bir MCP istemcisinin, bağlı sunucusunu kullanmak için yerel CLI sorguları çalıştırmasına gerek yoktur. Yerel olarak barındırılan bir sunucunun hâlâ kendi Syag kurulumuna ve grafiğine ihtiyacı vardır; barındırılan bir bağlantı ise istemcinin çalışma dizininde bulunmayan bir grafiği sunabilir. Beklenen araçlar eksikse, diğer kurulumun talimatlarını birbirinin yerine kullanılabilir gibi değerlendirmek yerine ilgili CLI kurulumunu veya MCP bağlantısını kontrol edin.

---

## Ajanınızı MCP üzerinden bağlayın

Install the local MCP extra from the official source. Configure the client with the absolute path to the installed `syag-mcp` executable and `--graph /absolute/project/syag-out/graph.json`. No hosted account is required. For OpenCode 2.x, see the [release notes](https://github.com/TheHalfMoon/Syag/releases/tag/v0.1.0) and the local guide.

| Araç | Ne yapar |
|---|---|
| `query_graph` | Düz dilde bir soru sorun, ilgili alt grafiği geri alın |
| `shortest_path` | İki düğümün nasıl bağlandığını izleyin |
| `get_node` / `get_neighbors` | Bir düğümü ve nelere dokunduğunu arayın |
| `get_community` / `god_nodes` | Tespit edilen kümeler ve en çok bağlantılı hub'lar |
| `get_section` | Grafiğin etiketli bir bölgesini okuyun |
| `graph_stats` | Grafiğin boyutu, dilleri ve kenar dökümü |

Sunucu ayrıca PR araçlarını da (`list_prs`, `get_pr_impact`, `triage_prs`) sunar; böylece ajanınız çekme isteklerini grafik bağlamıyla inceleyebilir.

---

## Raporda neler var

`GRAPH_REPORT.md`, geniş mimari inceleme için en çok bağlantılı bileşenleri, alt sistemleri ve anahtar yolları özetler. Grafiğin nasıl oluşturulduğu ve neler içerdiği: **[syag nasıl çalışır](../USER_GUIDE.md)**.

---

## Hangi dosyaları işler: ~40 languages

syag, ~40 programlama dilini yerel olarak tree-sitter AST ile ayrıştırır ve belgeleri, PDF'leri, görselleri ve ses/videoyu isteğe bağlı bir anlamsal geçiş aracılığıyla eşler. Tam liste: **[Desteklenen girdiler](../USER_GUIDE.md)**.

---

## Yaygın komutlar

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

Aşağıdaki [tam komut başvurusuna](#full-command-reference) bakın.

---

## Dosyaları yoksayma

syag, `.gitignore` dosyasına uyar ve `--exclude` kalıplarını ve proje `.syagignore` dosyasını destekler. Ayrıntılar: **[Yapılandırma](../USER_GUIDE.md)**.

## Proje yapılandırması

Bir çalıştırmaya değil projeye ait olan ayarlar için tarama kökünde bir `.syagrc` oluşturun. Satır başına bir `key=value`; `#` ile başlayan satırlar yorumdur.

**Belirsiz uzantılar.** Bazı uzantılar farklı projelerde farklı diller anlamına gelir: `.inc`, pfSense'de PHP, bir Delphi ağacında Pascal, başka yerlerde SQL veya assembly'dir; `.h`, C veya C++'tır; `.m`, Objective-C veya MATLAB'dır. syag'ın tek bir küresel varsayılan seçmesi gerekir ve yanlış seçtiğinde dosya başarısız olmaz: yanlış dil olarak ayrıştırılır ve bir avuç tesadüfi düğüm üretir, böylece gerçek semboller eksikken grafik dolu görünür. Uzantının reponuzda ne anlama geldiğini bildirin:

```
# .syagrc
# A language name:
language.inc=php
# Or an extension syag already knows:
language.tpl=.ts
# Baked into the git hooks (see Team setup):
viz_node_limit=0
```

Bildirim; sınıflandırma, çıkarıcı seçimi, dilbilgisi ve çözümleme, içe aktarmalar, `syag watch` ve AST önbelleği boyunca akar (farklı bir dil altında yeniden ayrıştırılan bir dosya asla eski girişi yeniden kullanmaz) ve aynı `.syagrc`, `extract`, `update`, hook'lar, MCP sunucusu ve `/syag` becerisi tarafından okunur. Bir yazım hatası stderr'de bir kez bildirilir ve tarama varsayılanlarla devam eder. Bildirimlerin önbellekleme, artımlı yeniden oluşturmalar ve içe aktarma çözümlemesiyle nasıl etkileştiği: **[Yapılandırma](../USER_GUIDE.md)**.

---

## Ekip kurulumu

Tüm ekibinizin aynı bağlamı sorgulaması için grafiği işleyin veya paylaşın ve çekme isteklerini grafik bağlamıyla inceleyin. Bkz. **[Ekibinizle bağlam paylaşın](../USER_GUIDE.md)** ve **[Çekme isteklerini inceleyin](../USER_GUIDE.md)**.

---

## Grafiği doğrudan kullanma

Yapay zeka asistanınızın ötesinde, `graph.json` dosyasını CLI'den doğrudan `syag query`, `syag path` ve `syag explain` ile sorgulayın. Birden fazla düğümle eşleşen bir ad, tahmin edilmek yerine adaylar listelenerek reddedilir. Komut dosyaları sonucu çıkış kodundan okuyabilir: `0` bir yanıt, `3` belirsiz bir ad, `4` eşleşen düğüm yok. Bkz. **[Daha iyi grafik soruları sorun](../USER_GUIDE.md)** ve **[sorgu başvurusu](../USER_GUIDE.md)**.

---

## Ortam değişkenleri

Arka uçlar, API anahtarları, hook davranışı ve ince ayar, ortam değişkenleriyle kontrol edilir. Tam tablo: **[Yapılandırma](../USER_GUIDE.md)**.

---

## Gizlilik

- **Kod dosyaları**: tree-sitter ile yerel olarak işlenir. Hiçbir şey makinenizden çıkmaz. Yalnızca koddan oluşan bir derlem API anahtarı gerektirmez: `syag extract` tamamen çevrimdışı çalışır. Karışık bir repoda, yalnızca kodu dizinlemek ve aksi takdirde bir LLM gerektirecek belgeleri/PDF'leri/görselleri atlamak için `--code-only` ekleyin.
- **Video / ses**: faster-whisper ile yerel olarak yazıya dökülür. Hiçbir şey makinenizden çıkmaz.
- **Belgeler, PDF'ler, görseller**: anlamsal çıkarım için yapay zeka asistanınıza gönderilir (`/syag` becerisi aracılığıyla, IDE oturumunuzun çalıştırdığı modeli kullanarak). Başsız (headless) `syag extract`, `GEMINI_API_KEY` / `GOOGLE_API_KEY` (Gemini), `MOONSHOT_API_KEY` (Kimi), `ANTHROPIC_API_KEY` (Claude), `OPENAI_API_KEY` (OpenAI), `DEEPSEEK_API_KEY` (DeepSeek), çalışan bir Ollama örneği (`OLLAMA_BASE_URL`), standart sağlayıcı zinciri üzerinden AWS kimlik bilgileri (Bedrock - API anahtarı gerekmez, IAM kullanır) veya `claude` CLI ikili dosyası (Claude Code - API anahtarı gerekmez, Claude aboneliğinizi kullanır) gerektirir. `--dedup-llm` bayrağı aynı anahtarı kullanır.
- **Veri ikametgahı**: `syag extract`, hangi API anahtarının ayarlandığına bağlı olarak hangi sağlayıcının kullanılacağını otomatik olarak algılar (öncelik: Gemini → Kimi → Claude → OpenAI → DeepSeek → Azure → Bedrock → Ollama). Veri ikametgahı gereksinimleri olan kod için `--backend ollama` (tamamen yerel) kullanın veya açık bir `--backend` bayrağı geçirin. Kimi (`MOONSHOT_API_KEY`), Çin'deki Moonshot AI sunucularına yönlendirir.
- **Telemetri yok**, kullanım takibi yok, analitik yok.
- **Sorgu günlüğü**: her `syag query`, `syag path`, `syag explain` ve MCP `query_graph` çağrısı, JSON Lines biçiminde `~/.cache/syag-queries.log` dosyasına kaydedilir (zaman damgası, soru, derlem, döndürülen düğümler, süre). Tam alt grafik yanıtları varsayılan olarak saklan**maz**. Devre dışı bırakmak için `SYAG_QUERY_LOG_DISABLE=1` ayarlayın veya kod yolunu devre dışı bırakmadan susturmak için `SYAG_QUERY_LOG=/dev/null` ayarlayın.

---

## Sorun giderme

Yaygın kurulum ve çıkarım sorunları ve bunların çözümleri: **[Sorun giderme](../USER_GUIDE.md)**.

---

## Tam komut başvurusu

Örneklerle birlikte her komut ve bayrak: **[CLI başvurusu](../USER_GUIDE.md)**.

---

## Reference additions

See [the full technical reference](../REFERENCE.md) for additional labeling limits, query configuration, the latest CLI options and examples. Hosted features are outside the local release. The original translated technical material is adapted from the licensed donor; native-language review is pending. The bare install command defaults to Claude Code; select your platform explicitly. Set SYAG_BACKEND=none for deterministic code-only use, because a backend can be auto-detected. Prefer the local guide for the current tested workflow.
