import base64
import hashlib
import re

import pytest

from syag import _vendor_scripts as vendor


@pytest.mark.parametrize("name", ["vis-network", "mermaid"])
def test_vendor_script_embeds_exact_verified_asset(name):
    version, digest, licenses = vendor._ASSETS[name]
    html = vendor.vendor_script(name)
    assert f'{name}@{version}' in html
    match = re.search(r'src="data:application/javascript;base64,([^"]+)"', html)
    assert match
    assert hashlib.sha256(base64.b64decode(match.group(1))).hexdigest() == digest
    assert not re.search(r'<script[^>]+src="https?://', html)
    assert "license notices" in html


def test_vendor_asset_tampering_fails_closed(monkeypatch):
    from pathlib import Path
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "vendor").mkdir()
        (root / "vendor" / "vis-network-9.1.6.min.js").write_bytes(b"tampered")
        vendor.vendor_script.cache_clear()
        monkeypatch.setattr(vendor, "files", lambda _: root)
        try:
            with pytest.raises(RuntimeError, match="integrity check"):
                vendor.vendor_script("vis-network")
        finally:
            vendor.vendor_script.cache_clear()
