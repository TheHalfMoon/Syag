# Syag — התחלה מהירה

Syag הופך קוד מקור ומסמכים מקומיים לגרף ידע שניתן לחיפוש עבור מפתחים ועוזרי תכנות.

## התקנה

התקינו Git ו-uv. החבילה עדיין לא פורסמה ב-PyPI; השתמשו במקור הרשמי.

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@main"
syag --help
~~~

## ניתוח מקומי

בתיקיית הפרויקט הגדירו את ה-backend לערך none. ניתוח הקוד אינו דורש מודל או API בתשלום.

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

## חיפוש ושילוב

החליפו את שמות הפונקציות בשמות מהפרויקט ובחרו רק את השילוב הדרוש. בדקו את התוצאות.

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## מידע נוסף

אפשר להגדיר Ollama מקומי למסמכים. המדריך המלא מתאר MCP, ייצוא, עדכונים ופרטיות. האתר והשירות המתארח עדיין אינם כלולים.

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)
