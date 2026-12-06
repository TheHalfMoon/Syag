# Syag — クイックスタート

Syag はローカルのソースコードと文書を、開発者やコーディングアシスタントが検索できる知識グラフに変換します。

## インストール

Git と uv をインストールしてください。PyPI にはまだ公開されていないため、公式ソースを使用します。

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@main"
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
