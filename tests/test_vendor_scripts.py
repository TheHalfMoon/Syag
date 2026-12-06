import base64
import hashlib
import re

import pytest

from syag import _vendor_scripts as vendor


@pytest.mark.parametrize("name", ["vis-network", "mermaid", "d3"])
def test_vendor_script_embeds_exact_verified_asset(name):
    version, digest, licenses = vendor._ASSETS[name]
    html = vendor.vendor_script(name)
    assert f'{name}@{version}' in html
    match = re.search(r'src="data:application/javascript;base64,([^"]+)"', html)
    assert match
    assert hashlib.sha256(base64.b64decode(match.group(1))).hexdigest() == digest
    assert not re.search(r'<script[^>]+src="https?://', html)
    assert "license notices" in html
    assert "<!--" not in html
    from html import unescape
    from importlib.resources import files

    notice = re.search(r'<template id="syag-license-[^"]+"><pre>(.*?)</pre></template>', html, re.DOTALL)
    assert notice
    root = files("syag").joinpath("vendor")
    for license in licenses:
        assert root.joinpath(f"{name}-{version}-{license}.txt").read_text(encoding="utf-8") in unescape(notice.group(1))


def test_vendor_asset_tampering_fails_closed(monkeypatch):
    from pathlib import Path
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "vendor").mkdir()
        (root / "vendor" / "vis-network-9.1.13.min.js").write_bytes(b"tampered")
        vendor.vendor_script.cache_clear()
        monkeypatch.setattr(vendor, "files", lambda _: root)
        try:
            with pytest.raises(RuntimeError, match="integrity check"):
                vendor.vendor_script("vis-network")
        finally:
            vendor.vendor_script.cache_clear()

def test_vis_network_pinned_string_tooltip_uses_innertext():
    """Keep the security boundary for untrusted tooltip text when bumping JS."""
    from importlib.resources import files

    version, _, _ = vendor._ASSETS["vis-network"]
    data = files("syag").joinpath("vendor", f"vis-network-{version}.min.js").read_text(encoding="utf-8")
    assert re.search(r"setText\((\w+)\)\{if\(\1 instanceof Element\).*?else this\.frame\.innerText=\1\}", data)
