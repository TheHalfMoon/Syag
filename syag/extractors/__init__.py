"""Per-language extractors, incrementally migrated out of syag/extract.py.

Dispatch still flows through syag.extract (the facade re-exports every
moved name), so importing from syag.extract keeps working unchanged.
LANGUAGE_EXTRACTORS is the registry seed; wiring dispatch through it is a
later, separate step. See MIGRATION.md for how to port another language.
"""
from __future__ import annotations

from pathlib import Path
from typing import Callable

from syag.extractors.apex import extract_apex
from syag.extractors.bash import extract_bash
from syag.extractors.blade import extract_blade
from syag.extractors.cobol import extract_cobol
from syag.extractors.commonlisp import extract_commonlisp
from syag.extractors.dart import extract_dart
from syag.extractors.dm import extract_dm, extract_dmf, extract_dmi, extract_dmm
from syag.extractors.elixir import extract_elixir
from syag.extractors.erlang import extract_erlang
from syag.extractors.fortran import extract_fortran
from syag.extractors.go import extract_go
from syag.extractors.json_config import extract_json
from syag.extractors.liquid import extract_liquid
from syag.extractors.shopify_theme_json import extract_shopify_theme_json
from syag.extractors.julia import extract_julia
from syag.extractors.markdown import extract_markdown
from syag.extractors.objc import extract_objc
from syag.extractors.pascal import extract_pascal
from syag.extractors.pascal_forms import extract_delphi_form, extract_lazarus_form
from syag.extractors.powershell import extract_powershell, extract_powershell_manifest
from syag.extractors.r import extract_r
from syag.extractors.razor import extract_razor
from syag.extractors.rust import extract_rust
from syag.extractors.sln import extract_sln
from syag.extractors.solidity import extract_solidity
from syag.extractors.sql import extract_sql
from syag.extractors.terraform import extract_terraform
from syag.extractors.verilog import extract_verilog
from syag.extractors.vbnet import extract_vbnet
from syag.extractors.zig import extract_zig

LANGUAGE_EXTRACTORS: dict[str, Callable[[Path], dict]] = {
    "apex": extract_apex,
    "bash": extract_bash,
    "blade": extract_blade,
    "cobol": extract_cobol,
    "liquid": extract_liquid,
    "shopify_theme_json": extract_shopify_theme_json,
    "commonlisp": extract_commonlisp,
    "dart": extract_dart,
    "delphi_form": extract_delphi_form,
    "dm": extract_dm,
    "dmf": extract_dmf,
    "dmi": extract_dmi,
    "dmm": extract_dmm,
    "elixir": extract_elixir,
    "erlang": extract_erlang,
    "fortran": extract_fortran,
    "go": extract_go,
    "json": extract_json,
    "julia": extract_julia,
    "lazarus_form": extract_lazarus_form,
    "markdown": extract_markdown,
    "objc": extract_objc,
    "pascal": extract_pascal,
    "powershell": extract_powershell,
    "powershell_manifest": extract_powershell_manifest,
    "r": extract_r,
    "razor": extract_razor,
    "rust": extract_rust,
    "sln": extract_sln,
    "solidity": extract_solidity,
    "sql": extract_sql,
    "terraform": extract_terraform,
    "verilog": extract_verilog,
    "vbnet": extract_vbnet,
    "zig": extract_zig,
}
