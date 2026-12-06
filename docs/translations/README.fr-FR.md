# Syag — Démarrage rapide

Syag transforme le code source et les documents locaux en un graphe de connaissances interrogeable pour les développeurs et assistants de programmation.

## Installation

Installez Git et uv. Le paquet n’est pas encore publié sur PyPI ; utilisez la source officielle.

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@main"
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
