# Syag — Быстрый старт

Syag превращает локальный исходный код и документы в граф знаний с поиском для разработчиков и помощников по программированию.

## Установка

Установите Git и uv. Пакет ещё не опубликован в PyPI; используйте официальный источник.

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@main"
syag --help
~~~

## Локальный анализ

В каталоге проекта установите backend в none. Для анализа кода не нужны модель или платный API.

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

## Поиск и интеграция

Замените имена функций именами из вашего проекта и выберите только нужную интеграцию. Проверяйте результаты.

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## Подробнее

Для документов можно настроить локальный Ollama. Полное руководство описывает MCP, экспорт, обновления и конфиденциальность. Сайт и размещённый сервис пока не входят в выпуск.

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)
