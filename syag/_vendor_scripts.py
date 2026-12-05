"""Pinned, package-local visualization bundles. No network fallback."""
from __future__ import annotations

import base64
import hashlib
from functools import lru_cache
from importlib.resources import files

_ASSETS = {
    "vis-network": ("9.1.6", "576bb887733eb01bb52ee75b90ef46d818454de5fddb5b616fb8a298d307ca12", ("LICENSE-MIT", "LICENSE-APACHE-2.0")),
    "mermaid": ("11.17.2", "581ed7d74bd9048d0e3a91363927d72ef22942d7722546b27f7cc29e35390eb8", ("LICENSE",)),
}


@lru_cache(maxsize=len(_ASSETS))
def vendor_script(name: str) -> str:
    """Embed exact trusted bytes in a standalone HTML file using a data URL.

    This avoids script tokenizer breakouts, relative asset paths, and CDN
    requests. Verify bundled bytes before encoding; never fetch at runtime.
    """
    version, digest, licenses = _ASSETS[name]
    root = files("syag").joinpath("vendor")
    stem = f"{name}-{version}"
    data = root.joinpath(f"{stem}.min.js").read_bytes()
    if hashlib.sha256(data).hexdigest() != digest:
        raise RuntimeError(f"Bundled visualization asset failed integrity check: {stem}")
    notices = "\n".join(root.joinpath(f"{stem}-{license}.txt").read_text(encoding="utf-8") for license in licenses)
    # The exported document redistributes the bundle, so keep license texts
    # with it. Prevent a comment terminator in the trusted license text.
    notices = notices.replace("-->", "-- >")
    encoded = base64.b64encode(data).decode("ascii")
    return (
        f"<!-- {stem} license notices\n{notices}\n-->\n"
        f'<script id="syag-vendor-{name}" data-version="{name}@{version}" '
        f'src="data:application/javascript;base64,{encoded}"></script>'
    )
