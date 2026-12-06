# Syag — 快速開始

Syag 將本機原始碼與文件轉換為可查詢的知識圖譜，供開發者與程式設計助理使用。

## 安裝

安裝 Git 和 uv。套件尚未發佈至 PyPI，請使用官方原始碼。

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@main"
syag --help
~~~

## 本機分析

在專案目錄中將 backend 設為 none。程式碼分析不需要模型或付費 API。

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

## 查詢與整合

將函式名稱替換為專案中的實際名稱，只選擇需要的整合。請驗證結果。

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## 更多資訊

可以設定本機 Ollama 處理文件。完整指南介紹 MCP、匯出、更新與隱私。網站與託管服務尚未包含在此版本中。

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)
