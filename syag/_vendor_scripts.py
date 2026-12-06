"""Pinned, package-local visualization bundles. No network fallback."""
from __future__ import annotations

import base64
import hashlib
import html
from functools import lru_cache
from importlib.resources import files

_ASSETS = {
    "d3": ("7.9.0", "f2094bbf6141b359722c4fe454eb6c4b0f0e42cc10cc7af921fc158fceb86539", ("LICENSE",)),
    "vis-network": ("9.1.13", "beb41e4d2f0a4119fb3b96112c57fab570002a8cdb5c9eb5993202d28d4ae736", ("LICENSE-MIT", "LICENSE-APACHE-2.0")),
    "mermaid": ("12.4.1", "9b5293fd4b93ee841010d1089147c585d2a29a7f9605070d2a0d8d3c32f90820", ("LICENSE",)),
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
    # Keep the original license texts in the exported document. An inert HTML
    # template with escaped text avoids raw comment-open sequences and preserves
    # the graph renderer's script-breakout invariant.
    notices = html.escape(notices, quote=False)
    encoded = base64.b64encode(data).decode("ascii")
    return (
        f'<template id="syag-license-{name}"><pre>{stem} license notices\n{notices}\n</pre></template>\n'
        f'<script id="syag-vendor-{name}" data-version="{name}@{version}" '
        f'src="data:application/javascript;base64,{encoded}"></script>'
    )
