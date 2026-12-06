# Syag — Pikaopas

Syag muuntaa paikallisen lähdekoodin ja asiakirjat haettavaksi tietämysgraafiksi kehittäjille ja koodausavustajille.

## Asennus

Asenna Git ja uv. Pakettia ei ole vielä julkaistu PyPI:ssä; käytä virallista lähdettä.

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@main"
syag --help
~~~

## Paikallinen analyysi

Aseta projektihakemistossa backend-arvoksi none. Koodin analyysi ei tällöin tarvitse mallia tai maksullista APIa.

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

## Haku ja integraatio

Korvaa funktioiden nimet projektisi nimillä ja valitse vain tarvittava integraatio. Tarkista tulokset.

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## Lisätietoja

Asiakirjoille voi määrittää paikallisen Ollaman. Koko opas käsittelee MCP:tä, vientiä, päivityksiä ja yksityisyyttä. Verkkosivusto ja isännöity palvelu eivät vielä kuulu julkaisuun.

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)
