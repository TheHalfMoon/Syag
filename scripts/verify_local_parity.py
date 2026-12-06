"""Compare a licensed reference checkout with Syag on identical tracked fixtures.

Usage: python scripts/verify_local_parity.py --reference-root /path/to/reference
       --reference-module <package> --output /path/to/new/receipt-directory

Use an environment containing both revisions' shared dependencies. This audit
runs only deterministic code extraction and local clustering; it does not
qualify model providers, external services or the hosted product.
"""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys


def canonical_graph(data: dict, fixture: Path) -> dict:
    """Normalize only fixture location, collection order and Syag version.

    In particular, do not rename source identifiers or community assignments.
    """
    def normalize(value):
        if isinstance(value, dict):
            return {key: normalize(item) for key, item in value.items()}
        if isinstance(value, list):
            return [normalize(item) for item in value]
        if isinstance(value, str):
            return value.replace(fixture.as_posix(), "<fixture>").replace(
                str(fixture), "<fixture>"
            )
        return value

    result = normalize(data)
    result.get("graph", {}).pop("syag_version", None)
    for key in ("nodes", "links", "hyperedges"):
        if key in result:
            result[key] = sorted(
                result[key], key=lambda row: json.dumps(row, sort_keys=True)
            )
    return result


def git(root: Path, *args: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(root), *args])


def inspect_help(help_text: str) -> dict:
    return {
        "flags": sorted(set(re.findall(r"(?<![\w-])--[a-z][\w-]*", help_text))),
        "commands": sorted(set(re.findall(
            r"(?m)^  ([a-z][\w-]*(?: (?:install|uninstall|status|add|remove|list|path|"
            r"guard install|guard uninstall|guard path|html|callflow-html|obsidian|wiki|"
            r"svg|graphml|neo4j|falkordb|multigraph))?)\s{2,}", help_text
        ))),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reference-root", type=Path, required=True)
    parser.add_argument("--reference-module", required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    reference = args.reference_root.resolve()
    current = Path(__file__).resolve().parents[1]
    output = args.output.resolve()
    if not re.fullmatch(r"[a-zA-Z_]\w*", args.reference_module):
        parser.error("reference module must be a simple Python identifier")
    output.mkdir(parents=True, exist_ok=False)
    paths = git(reference, "ls-files", "-z", "tests/fixtures").decode("utf-8").strip("\0").split("\0")
    if not paths or not paths[0]:
        raise RuntimeError("No tracked reference fixtures")

    results = []
    for role, module, repo in (
        ("reference", args.reference_module, reference),
        ("syag", "syag", current),
    ):
        # A Go package's node identity uses its parent directory's basename.
        # Both working directories must be named exactly the same.
        fixture = output / role / "fixture"
        fixture.mkdir(parents=True)
        for name in paths:
            rel = Path(name).relative_to("tests/fixtures")
            dst = fixture / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(reference / name, dst)
        env = {
            k: v for k, v in os.environ.items()
            if not k.endswith(("_API_KEY", "_TOKEN"))
            and not k.startswith(("SYAG_", args.reference_module.upper() + "_"))
        }
        env.update(PYTHONPATH=str(repo), PYTHONHASHSEED="0", PYTHONUTF8="1",
                   PYTHONDONTWRITEBYTECODE="1", SYAG_BACKEND="none")
        env[args.reference_module.upper() + "_BACKEND"] = "none"

        def run(*cmd: str) -> str:
            proc = subprocess.run(
                [sys.executable, "-m", module, *cmd], cwd=fixture, env=env,
                capture_output=True, encoding="utf-8", errors="replace", timeout=300,
            )
            (output / f"{role}-{cmd[0]}.log").write_text(
                proc.stdout + "\n" + proc.stderr, encoding="utf-8"
            )
            if proc.returncode:
                raise RuntimeError(f"{role} {cmd}: exit {proc.returncode}")
            return proc.stdout

        help_info = inspect_help(run("--help"))
        run("extract", ".", "--code-only", "--max-workers", "1")
        run("cluster-only", ".", "--no-label")
        graph = canonical_graph(
            json.loads((fixture / f"{module}-out" / "graph.json").read_text(encoding="utf-8")),
            fixture,
        )
        (output / f"{role}-canonical.json").write_text(
            json.dumps(graph, indent=2, sort_keys=True, ensure_ascii=False), encoding="utf-8"
        )
        results.append((help_info, graph))
    (ref_help, ref_graph), (cur_help, cur_graph) = results
    receipt = {
        "reference_revision": git(reference, "rev-parse", "HEAD").decode().strip(),
        "syag_revision": git(current, "rev-parse", "HEAD").decode().strip(),
        "tracked_fixture_files": len(paths),
        "discovered_command_count": len(ref_help["commands"]),
        "discovered_flag_count": len(ref_help["flags"]),
        "command_surface_equal": ref_help["commands"] == cur_help["commands"],
        "flag_surface_equal": ref_help["flags"] == cur_help["flags"],
        "canonical_graph_equal": ref_graph == cur_graph,
        "nodes": len(cur_graph["nodes"]),
        "edges": len(cur_graph["links"]),
        "communities": len({n.get("community") for n in cur_graph["nodes"]}),
        "normalization": ["absolute fixture location", "collection ordering", "syag_version metadata"],
    }
    (output / "receipt.json").write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(receipt, indent=2))
    return 0 if all(receipt[k] for k in ("command_surface_equal", "flag_surface_equal", "canonical_graph_equal")) else 1


if __name__ == "__main__":
    raise SystemExit(main())
