# Syag — クイックスタート

Syag はローカルのソースコードと文書を、開発者やコーディングアシスタントが検索できる知識グラフに変換します。

## インストール

Git と uv をインストールしてください。PyPI にはまだ公開されていないため、公式ソースを使用します。

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"
syag --help
~~~

## ローカル分析

プロジェクトのフォルダーで backend を none に設定します。コード分析にはモデルや有料 API は不要です。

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

## 検索と連携

関数名を実際のプロジェクトの名前に置き換え、必要な連携だけを選択してください。結果を確認してください。

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## 詳細情報

文書の分析にはローカルの Ollama を設定できます。完全なガイドでは MCP、エクスポート、更新、プライバシーを説明します。ウェブサイトとホスト型サービスはまだ含まれていません。

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)

---

## 何をするのか

そのまま使える内容は次のとおりです。

| 機能 | 得られるもの |
|---|---|
| **最も多く接続されたコンポーネント** | すべてが通って流れる概念 — グラフのハブ（*god nodes* とも呼ばれます） |
| **サブシステム** | グラフを凝集したグループに分割（Leiden *communities*）し、それぞれに LLM 不要のラベルを付けます |
| **Cross-file links** | `calls` / `imports` / `inherits` / `mixes_in` を tree-sitter AST により ~40 languages にわたって解決します |
| **Query, path, explain** | 質問する、2 つのものの間のパスをたどる、1 つの概念を説明する。すべて `graph.json` に対して行います |
| **Rationale + doc refs** | `# NOTE:` / `# WHY:` コメントや ADR/RFC の引用が一級ノードになり、コードにリンクされます |
| **Beyond code** | ドキュメント、PDF、画像、動画/音声がすべて同じグラフにマッピングされます |
| **Local-first** | コードは tree-sitter でローカルに解析されます（LLM なし、何もマシンの外に出ません）。ドキュメント/メディアに対する意味的なパスだけがバックエンドを呼び出し、それも設定した場合のみです |

---

## Syag を使うべきとき

コードベースを読み通すだけでなく、理解する必要があるときはグラフを使いましょう。

| 状況 | Syag に尋ねること |
|---|---|
| 慣れないプロジェクトに参加する | 「主要なコンポーネントがどうつながっているか説明して。」 |
| 共有コンポーネントを変更する | 「その呼び出し元と依存関係をたどって。」 |
| バグを調査する | 「このエンドポイントとストレージの間のパスを示して。」 |
| 以前の作業を見直す | 「関連する設計上の決定とメモを見つけて。」 |

---

## 前提条件

| 要件 | 最小 | 確認 | インストール |
|---|---|---|---|
| Python | 3.11.5–3.14 | `python --version` | [python.org](https://www.python.org/downloads/) |
| uv *(recommended)* | any | `uv --version` | `curl -LsSf https://astral.sh/uv/install.sh \| sh` |
| pipx *(alternative)* | any | `pipx --version` | `pip install pipx` |

**macOS クイックインストール（Homebrew）:**
```bash
brew install python@3.12 uv
```

**Windows クイックインストール:**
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

次に `syag install` を 1 回実行します。これは実行しているアシスタントを検出してスキルを登録するので、アシスタントごとのセットアップは不要です。AI アシスタントを開いて `/syag .` と入力してください。

アシスタントスキルをユーザープロファイルではなく現在のリポジトリにインストールするには、`--project` を追加します。

```bash
syag install --project
syag install --project --platform codex
```

プロジェクトスコープのインストールは現在のディレクトリの下に書き込まれます。例えば `.claude/skills/syag/SKILL.md` や `.agents/skills/syag/SKILL.md`（さらにスキルがオンデマンドで読み込む `references/` サイドカー）であり、コミット可能なファイルについては `git add` のヒントを出力します。プロジェクトスコープのインストールに対応するプラットフォーム別コマンドも同じフラグを受け付けます。例えば `syag claude install --project` や `syag codex install --project` です。

> [!TIP]
> `command not found`、Mac/Windows での `pip` の問題、PowerShell のクォート、`uvx` の使い方、git フックの PATH の癖、または strict モードに遭遇していますか？**[Installation](../USER_GUIDE.md)** と **[Troubleshooting](../USER_GUIDE.md)** を参照してください。

<details>
<summary><b>Pick your platform</b> (20+ assistants, click to expand)</summary>

| Platform | Install command |
|----------|----------------|
| Claude Code (Linux/Mac) | `syag install` |
| Claude Code (Windows) | `syag install` (auto-detected) or `syag install --platform windows` |
| CodeBuddy | `syag install --platform codebuddy` |
| Codex | `syag install --platform codex` （`$syag` で呼び出す） |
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

Codex のユーザーは、並列抽出のために `~/.codex/config.toml` の `[features]` の下に `multi_agent = true` も必要です。CodeBuddy は Claude Code と同じ Agent tool と PreToolUse hook の仕組みを使います。Factory Droid は並列サブエージェントのディスパッチに `Task` tool を使います。OpenClaw と Aider は逐次抽出を使います（これらのプラットフォームでの並列エージェントのサポートはまだ初期段階です）。Trae は並列サブエージェントのディスパッチに Agent tool を使い、`PreToolUse` hook には**対応していない**ため、AGENTS.md が常時稼働の仕組みになります。

`--platform agents`（別名 `--platform skills`）は、汎用のクロスフレームワーク [Agent-Skills](https://github.com/anthropics/skills) の場所を対象にします。グローバルインストールには仕様のユーザーグローバルな `~/.agents/skills/`（`npx skills` と仕様準拠のフレームワークが読み込む）を、プロジェクト（`--project`）インストールには `./.agents/skills/` を使います。素の `syag install` は設計上、単一プラットフォーム（Claude Code）のままです。`.agents/skills` を読み込む任意のフレームワークからスキルを発見可能にしたい場合は、名前付きの `agents` プラットフォームを使ってください。

Pi には `PreToolUse` hook がないため、`syag pi guard install` は（Pi 自身の `pi install <package directory>` を介して）ネイティブな Pi 拡張を登録し、Pi の `read`、`grep`、`find`、および検索系の `bash` 呼び出しの前に、インストール済みの `syag hook-guard` を実行します。新鮮/陳腐なグラフの判断と、`SYAG_HOOK_STRICT=1` によるセッションごとに 1 回のインデックス済み読み取り拒否は、同じポリシーから来るため、Pi は Claude Code の hook の挙動と一致します。ガイダンスは `<system-reminder source="syag">` ステアリングメッセージとして届きます。これには Pi 0.58.4 以降が必要です。それより前のバージョンでは、ステアリングメッセージが並列ツール呼び出しバッチの残りをスキップさせてしまいます。このパッケージは Syag のインストールに同梱されているため、Syag を永続的にインストールし（`uvx` ではなく `uv tool install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"` または `pipx install "syag @ git+https://github.com/TheHalfMoon/Syag.git@v0.1.0"`）、インストールまたはアップグレード後に Pi を再起動し、`syag pi guard uninstall` で削除してください。検査されるのはローカルファイルのターゲットのみです。この hook はプロジェクト外の絶対的な `PATH` エントリ上に `syag` があることを必要とし、2 秒、入力 256 KiB/出力 64 KiB の呼び出しに制限され、失敗時はオープンにフェイルします。同じパッケージは [Oh My Pi](https://github.com/can1357/oh-my-pi) にも読み込まれます: `omp plugin install "$(syag pi guard path)"`。登録されるパスには Python のバージョンと venv が含まれるため、いずれかを変更した後は `syag pi guard install` を再実行し、古いエントリは `pi remove <old path>` で削除してください。

> Codex は `/syag` の代わりに `$syag` を使います。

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

## アシスタントに常にグラフを使わせる

グラフを構築した後、プロジェクトでこれを 1 回実行します。

プロジェクトで `syag <platform> install` を 1 回実行します。例えば `syag claude install` や `syag codex install`（または `syag install --platform <name>`）です。

これは小さな設定ファイルを書き込み、コードベースに関する質問ではナレッジグラフを参照するよう、そしてレポート全体を読んだり生のファイルを grep したりするより `syag query "<question>"` のようなスコープ付きクエリを優先するよう、アシスタントに伝えます。

- **Hook プラットフォーム**（Claude Code、Gemini CLI）: 検索系のツール呼び出しの前に（Claude Code では、Read/Glob ツールでソースファイルを 1 つずつ読む前にも）hook が自動的に発火し、アシスタントをグラフのパスへ促します。
- **指示ファイルプラットフォーム**（Codex、OpenCode、Cursor など）: 永続的な指示ファイル（`AGENTS.md`、`.cursor/rules/` など）が同じクエリ優先のガイダンスを提供します。

`GRAPH_REPORT.md` は依然として幅広いアーキテクチャレビューに利用できます。

各プラットフォームが具体的にどのファイルを書き込むか（CodeBuddy の `CODEBUDDY.md` + `PreToolUse` hooks、Codex の `AGENTS.md`、Kilo のネイティブ `.kilo` プラグイン、Cursor の `alwaysApply` ルールなど）は、**[Always-on setup](../USER_GUIDE.md)** で扱っています。

すべてのプラットフォームから syag を一度に削除するには: `syag uninstall`（`--purge` を追加すると `syag-out/` も削除します）。または、プラットフォーム別コマンド（例: `syag claude uninstall`）を使います。

### CLI スキルか MCP 指示か？

`syag install` がインストールする指示と、Syag MCP 接続に付属する指示は、グラフをクエリする異なる方法を記述します。

| Setup | Guidance to use | Query access |
|---|---|---|
| ローカル CLI とインストール済みのアシスタントスキル | `syag install` が書き込んだプラットフォームの指示 | ローカルグラフ（デフォルトは `syag-out/`）に対して `syag query`、`syag path`、`syag explain` を実行します。 |
| 接続された Syag MCP サーバー | その接続の指示と、そのサーバーがリストするツール | その接続が提供するグラフに対して、リストされた MCP ツールを呼び出します。ツール名と説明はサーバーから来ます。 |

どちらも、幅広いソース検索の前にスコープ付きのグラフクエリを行うことを推奨します。アシスタントが実際にアクセスできるツールに合った指示を選んでください。どちらのブロックも、アシスタントの指示ファイルに対する普遍的な優先順位ルールを確立するものではありません。両方の統合を使う場合は、それぞれがどのグラフをクエリするかを特定し、2 つの無条件な指示ブロックを `AGENTS.md` にコピーするのではなく、主要なクエリパスを 1 つ選んでください。

`syag install` はローカルのアシスタント統合をインストールするものであり、MCP 接続を確立するものではありません。MCP クライアントは、接続先のサーバーを使うためにローカル CLI クエリを実行する必要はありません。ローカルでホストされるサーバーは依然として自身の Syag インストールとグラフを必要としますが、ホスト型の接続は、クライアントの作業ディレクトリに存在しないグラフを提供することがあります。期待したツールが見当たらない場合は、他方のセットアップの指示を相互に置き換え可能なものとして扱うのではなく、該当する CLI インストールや MCP 接続を確認してください。

---

## MCP 経由でエージェントを接続する

Install the local MCP extra from the official source. Configure the client with the absolute path to the installed `syag-mcp` executable and `--graph /absolute/project/syag-out/graph.json`. No hosted account is required. For OpenCode 2.x, see the [release notes](https://github.com/TheHalfMoon/Syag/releases/tag/v0.1.0) and the local guide.

| ツール | 何をするか |
|---|---|
| `query_graph` | 自然言語で質問すると、関連するサブグラフが返ってきます |
| `shortest_path` | 2 つのノードがどうつながっているかをたどります |
| `get_node` / `get_neighbors` | ノードと、それが接しているものを調べます |
| `get_community` / `god_nodes` | 検出されたコミュニティと、最も多く接続されたハブ |
| `get_section` | グラフのラベル付き領域を読み取ります |
| `graph_stats` | グラフのサイズ、言語、エッジの内訳 |

サーバーは PR ツール（`list_prs`、`get_pr_impact`、`triage_prs`）も公開しており、エージェントはグラフのコンテキストでプルリクエストをレビューできます。

---

## レポートの中身

`GRAPH_REPORT.md` は、幅広いアーキテクチャレビューのために 最も多く接続されたコンポーネント、サブシステム、主要なパスを要約します。グラフがどう構築され、何を含むかは **[How syag works](../USER_GUIDE.md)** を参照してください。

---

## 扱えるファイル: ~40 languages

syag は ~40 programming languages を tree-sitter AST でローカルに解析し、ドキュメント、PDF、画像、音声/動画を任意の意味的パスを通してマッピングします。完全なリストは **[Supported inputs](../USER_GUIDE.md)** を参照してください。

---

## よく使うコマンド

```bash
/syag .                        # build graph for current folder
/syag ./docs --update          # re-extract only changed files
/syag . --cluster-only         # rerun clustering without re-extracting
/syag . --cluster-only --resolution 1.5      # より粒度の細かいサブシステム
/syag . --cluster-only --exclude-hubs 99     # 最も多く接続されたコンポーネントのランキングからユーティリティのスーパーハブを除外する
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
syag prs --conflicts           # グラフのサブシステムを共有する PR: マージ順序のリスク
```

下記の[完全なコマンドリファレンス](#full-command-reference)を参照してください。

---

## ファイルの無視

syag は `.gitignore` を尊重し、`--exclude` パターンとプロジェクトの `.syagignore` をサポートします。詳細は **[Configuration](../USER_GUIDE.md)** を参照してください。

## プロジェクト設定

1 回の実行ではなくプロジェクトに属する設定のために、スキャンのルートに `.syagrc` を作成します。1 行につき 1 つの `key=value` で、`#` で始まる行はコメントです。

**あいまいな拡張子。** いくつかの拡張子は、プロジェクトによって異なる言語を意味します。`.inc` は pfSense では PHP、Delphi のツリーでは Pascal、それ以外では SQL やアセンブリです。`.h` は C か C++、`.m` は Objective-C か MATLAB です。syag はグローバルなデフォルトを 1 つ選ばなければならず、選択を誤ってもファイルは失敗しません。誤った言語として解析され、わずかな付随的ノードを生成するため、実際のシンボルが欠けているのにグラフは中身があるように見えます。その拡張子がリポジトリで何を意味するかを宣言してください。

```
# .syagrc
# A language name:
language.inc=php
# Or an extension syag already knows:
language.tpl=.ts
# Baked into the git hooks (see Team setup):
viz_node_limit=0
```

この宣言は、分類、抽出器の選択、文法と解決、インポート、`syag watch`、AST キャッシュ（別の言語で再解析されたファイルは古いエントリを決して再利用しません）を通じて反映され、同じ `.syagrc` は `extract`、`update`、hooks、MCP サーバー、`/syag` スキルによって読み込まれます。タイプミスは stderr に 1 回報告され、スキャンはデフォルトで続行します。宣言がキャッシュ、インクリメンタルな再構築、インポート解決とどう相互作用するかは **[Configuration](../USER_GUIDE.md)** を参照してください。

---

## チームのセットアップ

グラフをコミットまたは共有して、チーム全体が同じコンテキストをクエリできるようにし、グラフのコンテキストでプルリクエストをレビューします。**[Share context with your team](../USER_GUIDE.md)** と **[Review pull requests](../USER_GUIDE.md)** を参照してください。

---

## グラフを直接使う

AI アシスタントに加えて、`syag query`、`syag path`、`syag explain` で CLI から直接 `graph.json` をクエリできます。複数のノードに一致する名前は、推測するのではなく候補を列挙して拒否されます。スクリプトは終了コードから結果を読み取れます。`0` は答え、`3` はあいまいな名前、`4` は一致するノードなし、です。**[Ask better graph questions](../USER_GUIDE.md)** と **[query reference](../USER_GUIDE.md)** を参照してください。

---

## 環境変数

バックエンド、API key、hook の挙動、チューニングは環境変数で制御します。完全な表は **[Configuration](../USER_GUIDE.md)** を参照してください。

---

## プライバシー

- **コードファイル**: tree-sitter を介してローカルで処理されます。何もマシンの外に出ません。コードのみのコーパスは API key を必要としません。`syag extract` は完全にオフラインで実行されます。混在リポジトリでは、`--code-only` を追加するとコードだけをインデックス化し、本来 LLM を必要とするドキュメント/PDF/画像をスキップします。
- **動画 / 音声**: faster-whisper でローカルに書き起こされます。何もマシンの外に出ません。
- **ドキュメント、PDF、画像**: 意味的抽出のために AI アシスタントに送られます（`/syag` スキルを介し、IDE セッションが実行するモデルを使用）。ヘッドレスの `syag extract` は、`GEMINI_API_KEY` / `GOOGLE_API_KEY`（Gemini）、`MOONSHOT_API_KEY`（Kimi）、`ANTHROPIC_API_KEY`（Claude）、`OPENAI_API_KEY`（OpenAI）、`DEEPSEEK_API_KEY`（DeepSeek）、稼働中の Ollama インスタンス（`OLLAMA_BASE_URL`）、標準のプロバイダチェーン経由の AWS 認証情報（Bedrock、API key 不要、IAM を使用）、または `claude` CLI バイナリ（Claude Code、API key 不要、あなたの Claude サブスクリプションを使用）を必要とします。`--dedup-llm` フラグは同じ key を使います。
- **データ所在地**: `syag extract` は、どの API key が設定されているかに基づいて使用するプロバイダを自動検出します（優先順位: Gemini → Kimi → Claude → OpenAI → DeepSeek → Azure → Bedrock → Ollama）。データ所在地の要件があるコードには、`--backend ollama`（完全にローカル）を使うか、明示的な `--backend` フラグを渡してください。Kimi（`MOONSHOT_API_KEY`）は中国の Moonshot AI サーバーへルーティングされます。
- **テレメトリなし**、使用状況の追跡なし、分析なし。
- **クエリのログ記録**: すべての `syag query`、`syag path`、`syag explain`、および MCP `query_graph` の呼び出しは、JSON Lines 形式で `~/.cache/syag-queries.log` に記録されます（タイムスタンプ、質問、コーパス、返されたノード、所要時間）。完全なサブグラフのレスポンスはデフォルトでは**保存されません**。`SYAG_QUERY_LOG_DISABLE=1` を設定するとオプトアウトでき、`SYAG_QUERY_LOG=/dev/null` を設定するとコードパスを無効化せずに静かにできます。

---

## トラブルシューティング

よくあるインストールと抽出の問題とその修正: **[Troubleshooting](../USER_GUIDE.md)**。

---

## 完全なコマンドリファレンス

すべてのコマンドとフラグ、例付き: **[CLI reference](../USER_GUIDE.md)**。

---

## Reference additions

See [the full technical reference](../REFERENCE.md) for additional labeling limits, query configuration, the latest CLI options and examples. Hosted features are outside the local release. The original translated technical material is adapted from the licensed donor; native-language review is pending. The bare install command defaults to Claude Code; select your platform explicitly. Set SYAG_BACKEND=none for deterministic code-only use, because a backend can be auto-detected. Prefer the local guide for the current tested workflow.
