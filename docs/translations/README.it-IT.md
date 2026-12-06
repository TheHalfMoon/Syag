# Syag — Avvio rapido

Syag trasforma codice sorgente e documenti locali in un grafo di conoscenza interrogabile per sviluppatori e assistenti di programmazione.

## Installazione

Installa Git e uv. Il pacchetto non è ancora pubblicato su PyPI; usa la fonte ufficiale.

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@main"
syag --help
~~~

## Analisi locale

Nella cartella del progetto imposta il backend su none. L’analisi del codice non richiede modelli o API a pagamento.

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

## Ricerca e integrazione

Sostituisci i nomi delle funzioni con quelli del tuo progetto e scegli solo l’integrazione necessaria. Verifica i risultati.

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## Altre informazioni

Per i documenti puoi configurare Ollama in locale. La guida completa descrive MCP, esportazioni, aggiornamenti e privacy. Il sito e il servizio ospitato non sono ancora inclusi.

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)
