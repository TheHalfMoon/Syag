# Syag — Mulai cepat

Syag mengubah kode sumber dan dokumen lokal menjadi graf pengetahuan yang dapat ditelusuri oleh pengembang dan asisten pemrograman.

## Instalasi

Instal Git dan uv. Paket belum diterbitkan di PyPI; gunakan sumber resmi.

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@main"
syag --help
~~~

## Analisis lokal

Di folder proyek, atur backend ke none. Analisis kode tidak membutuhkan model atau API berbayar.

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

## Pencarian dan integrasi

Ganti nama fungsi dengan nama dalam proyek Anda dan pilih hanya integrasi yang diperlukan. Periksa hasilnya.

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## Informasi lanjutan

Ollama lokal dapat dikonfigurasi untuk dokumen. Panduan lengkap mencakup MCP, ekspor, pembaruan, dan privasi. Situs web dan layanan terkelola belum termasuk.

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)
