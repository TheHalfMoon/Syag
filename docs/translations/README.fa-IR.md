# Syag — شروع سریع

Syag کد منبع و اسناد محلی را به گراف دانش قابل جستجو برای توسعه‌دهندگان و دستیارهای برنامه‌نویسی تبدیل می‌کند.

## نصب

Git و uv را نصب کنید. بسته هنوز در PyPI منتشر نشده است؛ از منبع رسمی استفاده کنید.

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@main"
syag --help
~~~

## تحلیل محلی

در پوشه پروژه، backend را روی none تنظیم کنید. تحلیل کد در این حالت به مدل یا API پولی نیاز ندارد.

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

## جستجو و یکپارچه‌سازی

نام توابع را با نام‌های واقعی پروژه جایگزین کنید و تنها یکپارچه‌سازی موردنیاز را انتخاب کنید. نتایج را بررسی کنید.

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## اطلاعات بیشتر

برای اسناد می‌توانید Ollama محلی را تنظیم کنید. راهنمای کامل MCP، خروجی‌ها، به‌روزرسانی و حریم خصوصی را توضیح می‌دهد. وب‌سایت و سرویس میزبانی‌شده هنوز در این نسخه نیستند.

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)
