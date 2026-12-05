```powershell
# Detect Python with syag — uv/pipx-aware (fixes #831)
New-Item -ItemType Directory -Force -Path syag-out | Out-Null
$SYAG_PYTHON = $null

function Find-SyagPython([switch]$ForInstall) {
    # 1. uv tool install — 'uv tool dir' is authoritative, respects UV_TOOL_DIR automatically
    if (Get-Command uv -ErrorAction SilentlyContinue) {
        $uvDir = (uv tool dir 2>$null).Trim()
        if ($uvDir) {
            $py = Join-Path $uvDir "syag\Scripts\python.exe"
            if (Test-Path $py) {
                & $py -c "import syag" 2>$null
                if ($LASTEXITCODE -eq 0) { return $py }
            }
        }
    }
    # 2. pipx install — 'pipx environment' respects PIPX_HOME automatically
    if (Get-Command pipx -ErrorAction SilentlyContinue) {
        $venvs = (pipx environment --value PIPX_LOCAL_VENVS 2>$null).Trim()
        if ($venvs) {
            $py = Join-Path $venvs "syag\Scripts\python.exe"
            if (Test-Path $py) {
                & $py -c "import syag" 2>$null
                if ($LASTEXITCODE -eq 0) { return $py }
            }
        }
    }
    # 3. Active environment, Python Install Manager shim, and registered runtimes
    $pyCmd = Get-Command python -ErrorAction SilentlyContinue
    $candidates = @(
        if ($pyCmd) { $pyCmd.Source }
        if ($env:LOCALAPPDATA) { Join-Path $env:LOCALAPPDATA "Python\bin\python.exe" }
        if (Get-Command py -ErrorAction SilentlyContinue) {
            foreach ($line in (py -0p 2>$null)) {
                if ($line -match '^\s*-\S+\s+(?:\*\s*)?(.+?)\s*$') {
                    $Matches[1].Trim('"')
                }
            }
        }
    )
    $probe = "import syag, sys; print(sys.executable)"
    if ($ForInstall) {
        $probe = "import sys; sys.exit(1) if not (3,11,5) <= sys.version_info[:3] < (3,15) else print(sys.executable)"
    }
    foreach ($candidate in $candidates) {
        if (Test-Path -LiteralPath $candidate -PathType Leaf) {
            $exe = & $candidate -c $probe 2>$null
            if ($LASTEXITCODE -eq 0 -and $exe) { return $exe.Trim() }
        }
    }
    return $null
}

# Try to find the right Python (uv → pipx → active env)
$SYAG_PYTHON = Find-SyagPython

# Not found — install then re-detect
if (-not $SYAG_PYTHON) {
    if (Get-Command uv -ErrorAction SilentlyContinue) {
        uv tool install --upgrade "syag @ git+https://github.com/TheHalfMoon/Syag.git@main" -q 2>&1 | Select-Object -Last 3
    } else {
        $installPython = Find-SyagPython -ForInstall
        if (-not $installPython) { throw "Syag needs Python 3.11.5 through 3.14." }
        & $installPython -m pip install "syag @ git+https://github.com/TheHalfMoon/Syag.git@main" -q 2>&1 | Select-Object -Last 3
    }
    $SYAG_PYTHON = Find-SyagPython
    if (-not $SYAG_PYTHON) { throw "Could not find an interpreter with syag installed." }
}

# Save interpreter path — all subsequent steps read this.
# `Out-File -Encoding utf8` always writes a BOM on Windows PowerShell 5.1 (utf8NoBOM
# only exists from PowerShell 6), and that BOM rides into the saved path, so the hook
# rebuild fails with WinError 123 (#3028). WriteAllText with an explicit BOM-less
# encoding writes the bytes POSIX writes, and adds no trailing newline.
$Utf8NoBom = New-Object System.Text.UTF8Encoding $false
[System.IO.File]::WriteAllText((Join-Path $PWD 'syag-out\.syag_python'), [string]$SYAG_PYTHON, $Utf8NoBom)
# Save scan root so `syag update` (no args) knows where to look next time.
# INPUT_PATH is captured through a single-quoted (literal) here-string, never
# substituted directly into the command line: an unquoted bareword argument
# substituted here would let a malicious path (a stray `;`, `|`, or `$(...)`)
# execute as script code the moment this line runs.
$InputPathRaw = @'
INPUT_PATH
'@
[System.IO.File]::WriteAllText((Join-Path $PWD 'syag-out\.syag_root'), (Resolve-Path $InputPathRaw.Trim()).Path, $Utf8NoBom)
```

If the import succeeds, print nothing and move straight to Step 2.

**In every subsequent block, run Python through the saved interpreter — `& (Get-Content syag-out\.syag_python)` in place of a bare `python3` — so every step uses the interpreter that actually has syag.**
