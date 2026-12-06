# Syag — Швидкий старт

Syag перетворює локальний вихідний код і документи на граф знань із пошуком для розробників та помічників програмування.

## Встановлення

Встановіть Git і uv. Пакет ще не опубліковано в PyPI; використовуйте офіційне джерело.

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@main"
syag --help
~~~

## Локальний аналіз

У каталозі проєкту встановіть backend у none. Для аналізу коду не потрібні модель або платний API.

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

## Пошук та інтеграція

Замініть назви функцій назвами зі свого проєкту й оберіть лише потрібну інтеграцію. Перевіряйте результати.

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## Докладніше

Для документів можна налаштувати локальний Ollama. Повний посібник охоплює MCP, експорт, оновлення й конфіденційність. Вебсайт і розміщений сервіс ще не включено.

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)
