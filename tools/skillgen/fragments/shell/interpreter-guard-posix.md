```bash
if [ ! -f syag-out/.syag_python ]; then
    SYAG_BIN=$(which syag 2>/dev/null)
    if [ -n "$SYAG_BIN" ]; then
        PYTHON=$(head -1 "$SYAG_BIN" | tr -d '#!')
        case "$PYTHON" in *[!a-zA-Z0-9/_.@-]*) PYTHON="python3" ;; esac
    else
        PYTHON="python3"
    fi
    mkdir -p syag-out
    "$PYTHON" -c "import sys; open('syag-out/.syag_python', 'w', encoding='utf-8').write(sys.executable)"
fi
```
