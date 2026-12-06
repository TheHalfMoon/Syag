# Syag

Syag أداة مفتوحة المصدر لفهم المشاريع البرمجية وتحويل الشيفرة والمستندات إلى رسم معرفي قابل للبحث، واستخدامه مع مساعدي البرمجة. يعمل التحليل البنيوي للشيفرة محلياً دون نموذج ذكاء اصطناعي أو رسوم API.

## التثبيت

ثبّت Git وuv، ثم نفّذ:

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@main"
syag --help
~~~

هذه نسخة قيد التأهيل للإصدار 0.1.0. لم تُنشر الحزمة على PyPI بعد؛ استخدم المصدر الرسمي.

## إنشاء الرسم المعرفي

من داخل مشروعك، على Windows PowerShell:

~~~powershell
$env:SYAG_BACKEND = 'none'
syag extract . --code-only --max-workers 1
syag cluster-only . --no-label
~~~

على Linux وmacOS:

~~~sh
export SYAG_BACKEND=none
syag extract . --code-only --max-workers 1
syag cluster-only . --no-label
~~~

افتح syag-out/graph.html في المتصفح. يتوفر أيضاً الرسم الشجري وعرض تدفق الاستدعاءات دون اتصال خارجي:

~~~sh
syag tree
syag export callflow-html
~~~

## البحث والتكاملات

~~~sh
syag query "authentication"
syag explain "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

استبدل أسماء الدوال بما يوجد في مشروعك. اختر تكامل المساعد المناسب فقط، وراجع الملفات والخطافات الناتجة قبل استخدامها. يمكن تشغيل خادم MCP محلياً باستخدام syag-mcp، وتوصيله بالمساعد عن طريق مسارات مطلقة للبرنامج والرسم المعرفي.

## تحليل المستندات محلياً

بعد تثبيت Ollama وتشغيل خادمه المحلي:

~~~sh
ollama pull qwen2.5:3b
~~~

في PowerShell:

~~~powershell
$env:OLLAMA_BASE_URL = 'http://127.0.0.1:11434/v1'
$env:SYAG_BACKEND = 'ollama'
syag extract . --backend ollama --model qwen2.5:3b --max-workers 1 --max-concurrency 1 --api-timeout 180
~~~

في Bash أو Zsh استخدم export بدلاً من تعيين متغيرات PowerShell. يحتاج تنزيل النموذج أول مرة إلى الإنترنت. تحقق من صحة النتائج؛ قد يخطئ النموذج في العلاقات أو أسماء الكيانات.

## التحديث والتصدير والخصوصية

~~~sh
syag update .
syag watch .
syag export wiki
syag export obsidian
syag export graphml
syag export svg
~~~

أوقف المراقبة باستخدام Ctrl+C. استخدم .syagignore لاستبعاد الملفات الحساسة، وراجع الرسم والتقارير قبل مشاركتها. لا تستخدم مزوداً خارجياً لمعالجة محتوى خاص دون تصريح. لا توجد خدمة مستضافة أو اشتراكات ضمن الإصدار المحلي الحالي.

للتفاصيل الكاملة والأوامر والإعدادات المتقدمة، راجع [دليل الاستخدام الإنجليزي](../USER_GUIDE.md) و[البنية المعمارية](../../ARCHITECTURE.md) و[حالة التأهيل](../qualification/product-completion.md).
