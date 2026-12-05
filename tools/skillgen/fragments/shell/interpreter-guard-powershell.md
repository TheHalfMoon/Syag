```powershell
if (-not (Test-Path syag-out\.syag_python)) {
    $SYAG_PYTHON = $null
    $syagCmd = Get-Command syag -ErrorAction SilentlyContinue
    if ($syagCmd) {
        # The interpreter that owns the syag entry point sits next to it
        # (<env>\Scripts\python.exe for uv tool, pipx, and venv installs).
        $py = Join-Path (Split-Path $syagCmd.Source) "python.exe"
        if (Test-Path $py) { $SYAG_PYTHON = $py }
    }
    if (-not $SYAG_PYTHON) { $SYAG_PYTHON = "python" }
    New-Item -ItemType Directory -Force -Path syag-out | Out-Null
    & $SYAG_PYTHON -c "import sys; open('syag-out/.syag_python', 'w', encoding='utf-8').write(sys.executable)"
}
```
