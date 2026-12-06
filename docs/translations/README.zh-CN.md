# Syag — 快速开始

Syag 将本地源代码和文档转换为可查询的知识图谱，供开发者和编程助手使用。

## 安装

安装 Git 和 uv。软件包尚未发布到 PyPI，请使用官方源码。

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@main"
syag --help
~~~

## 本地分析

在项目目录中将 backend 设置为 none。代码分析不需要模型或付费 API。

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

## 查询与集成

将函数名替换为项目中的实际名称，只选择需要的集成。请验证结果。

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## 更多信息

可以配置本地 Ollama 处理文档。完整指南介绍 MCP、导出、更新和隐私。网站和托管服务尚未包含在此版本中。

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)
