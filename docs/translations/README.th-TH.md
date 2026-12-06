# Syag — เริ่มต้นใช้งานอย่างรวดเร็ว

Syag แปลงซอร์สโค้ดและเอกสารในเครื่องเป็นกราฟความรู้ที่ค้นหาได้สำหรับนักพัฒนาและผู้ช่วยเขียนโปรแกรม

## การติดตั้ง

ติดตั้ง Git และ uv แพ็กเกจยังไม่ได้เผยแพร่บน PyPI ให้ใช้แหล่งที่มาอย่างเป็นทางการ

~~~sh
uv tool install --python 3.12 "syag[mcp,ollama,watch,pdf,office,svg,sql] @ git+https://github.com/TheHalfMoon/Syag.git@main"
syag --help
~~~

## การวิเคราะห์ในเครื่อง

ตั้งค่า backend เป็น none ในโฟลเดอร์โปรเจกต์ การวิเคราะห์โค้ดจึงไม่ต้องใช้โมเดลหรือ API แบบเสียเงิน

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

## การค้นหาและการเชื่อมต่อ

แทนชื่อฟังก์ชันด้วยชื่อจริงในโปรเจกต์และเลือกเฉพาะการเชื่อมต่อที่ต้องการ ตรวจสอบผลลัพธ์

~~~sh
syag query "authentication"
syag path "login" "validate_token"
syag install --project --platform codex
~~~

## ข้อมูลเพิ่มเติม

สามารถตั้งค่า Ollama ในเครื่องสำหรับเอกสารได้ คู่มือฉบับเต็มครอบคลุม MCP การส่งออก การอัปเดต และความเป็นส่วนตัว เว็บไซต์และบริการโฮสต์ยังไม่รวมอยู่ในรุ่นนี้

- [English user guide](../USER_GUIDE.md)
- [Architecture](../../ARCHITECTURE.md)
- [Qualification](../qualification/product-completion.md)
