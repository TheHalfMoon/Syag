# Syag — Tezkor boshlash

Syag mahalliy manba kodi va hujjatlarni dasturchilar hamda kodlash yordamchilari uchun qidiriladigan bilim grafigiga aylantiradi.

## O‘rnatish

Git va uv ni o‘rnating. Paket hali PyPI da e’lon qilinmagan; rasmiy manbadan foydalaning.

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@main"
syag --help
~~~

## Mahalliy tahlil

Loyiha papkasida backend qiymatini none qilib belgilang. Kod tahlili uchun model yoki pulli API kerak emas.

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

## Qidiruv va integratsiya

Funksiya nomlarini loyihangizdagi nomlar bilan almashtiring va faqat kerakli integratsiyani tanlang. Natijalarni tekshiring.

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## Batafsil

Hujjatlar uchun mahalliy Ollama sozlanishi mumkin. To‘liq qo‘llanma MCP, eksport, yangilanish va maxfiylikni qamrab oladi. Veb-sayt va joylashtirilgan xizmat hali kiritilmagan.

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)
