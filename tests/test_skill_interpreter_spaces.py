"""Generated POSIX invocations must quote the persisted interpreter path."""
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
TOKEN = '$(cat syag-out/.syag_python)'
QUOTED = '"' + TOKEN + '"'


def test_generated_interpreter_calls_are_quoted():
    files = list((ROOT / "syag").glob("skill*.md")) + list((ROOT / "syag/skills").rglob("*.md"))
    count = 0
    for path in files:
        for line in path.read_text(encoding="utf-8").splitlines():
            if re.match(r'^\s*"?\$\(cat syag-out/\.syag_python\)"? -[cm]\b', line):
                count += 1
                assert line.lstrip().startswith(QUOTED), (path, line)
    assert count > 50


@pytest.mark.skipif(sys.platform == "win32" or not shutil.which("bash"), reason="requires POSIX bash")
def test_real_generated_invocation_accepts_spaced_executable(tmp_path):
    skill = (ROOT / "syag/skill.md").read_text(encoding="utf-8")
    opener = next(line for line in skill.splitlines() if line.startswith(QUOTED + ' -c "'))
    exe = tmp_path / "python with spaces"
    exe.symlink_to(sys.executable)
    (tmp_path / "syag-out").mkdir()
    (tmp_path / "syag-out/.syag_python").write_text(str(exe), encoding="utf-8")
    result = subprocess.run(["bash", "-c", opener + "print(123)" + '"'], cwd=tmp_path, capture_output=True, text=True, timeout=20)
    assert result.returncode == 0, result.stderr
    assert result.stdout.strip() == "123"
