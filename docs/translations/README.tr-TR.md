# Syag — Hızlı başlangıç

Syag, yerel kaynak kodu ve belgeleri geliştiriciler ve kodlama asistanları için sorgulanabilir bir bilgi grafiğine dönüştürür.

## Kurulum

Git ve uv kurun. Paket henüz PyPI'da yayımlanmadı; resmi kaynağı kullanın.

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@main"
syag --help
~~~

## Yerel analiz

Proje klasöründe backend değerini none olarak ayarlayın. Kod analizi için model veya ücretli API gerekmez.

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

## Arama ve entegrasyon

Fonksiyon adlarını projenizdekilerle değiştirin ve yalnızca gerekli entegrasyonu seçin. Sonuçları doğrulayın.

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## Daha fazla bilgi

Belgeler için yerel Ollama yapılandırılabilir. Tam kılavuz MCP, dışa aktarma, güncelleme ve gizliliği kapsar. Web sitesi ve barındırılan hizmet henüz dahil değildir.

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)
