"""Run real Gemini CLI and Droid MCP host contract tests with synthetic model responses.

No paid inference, no existing user settings. The fixture provider accepts only
loopback requests and emits only query_graph and tool-discovery calls.
Droid requires explicit opt-in to the isolated high-autonomy contract test.
This is not model reasoning qualification.
"""
from __future__ import annotations

import argparse
import http.server
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import threading


EDGE = "EDGE login() --calls [EXTRACTED context=call]--> authentication()"


def safe_env(home: Path) -> dict[str, str]:
    env = {
        k: v for k, v in os.environ.items()
        if not k.endswith(("_API_KEY", "_TOKEN"))
        and not k.startswith(("GEMINI_", "GOOGLE_", "SYAG_", "AWS_", "ANTHROPIC_",
                              "OPENAI_", "OLLAMA_", "FACTORY_"))
        and k.lower() not in ("http_proxy", "https_proxy", "all_proxy")
    }
    env.update(
        HOME=str(home), USERPROFILE=str(home),
        XDG_CONFIG_HOME=str(home / "config"), XDG_CACHE_HOME=str(home / "cache"),
        SYAG_BACKEND="none", NO_PROXY="127.0.0.1,localhost", DISABLE_TELEMETRY="1",
        GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=str(home / ".gitconfig"),
    )
    return env


class FixtureProvider(http.server.BaseHTTPRequestHandler):
    """A deterministic protocol fixture, not an AI model."""

    def log_message(self, *_args):
        pass

    def send_body(self, value, *, sse=False, openai=False):
        if sse:
            if openai:
                body = "".join("data: " + json.dumps(x) + "\n\n" for x in value)
                body += "data: [DONE]\n\n"
            else:
                body = "data: " + json.dumps(value) + "\n\n"
        else:
            body = json.dumps(value)
        data = body.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream" if sse else "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        self.send_body({"models": [{
            "name": "models/gemini-2.5-flash", "displayName": "Local contract fixture",
            "inputTokenLimit": 32768, "outputTokenLimit": 8192,
            "supportedGenerationMethods": ["generateContent", "streamGenerateContent", "countTokens"],
        }]})

    def do_POST(self):
        size = int(self.headers.get("Content-Length", "0"))
        if not 0 < size <= 4_000_000:
            self.send_error(413)
            return
        body = json.loads(self.rfile.read(size))
        path = self.path.split("?")[0]
        if "countTokens" in path:
            self.send_body({"totalTokens": 1200})
        elif "generateContent" in path or "streamGenerateContent" in path:
            self.gemini(body, "streamGenerateContent" in path)
        elif path.endswith("/chat/completions"):
            self.droid(body)
        else:
            self.send_error(404)

    def gemini(self, body, stream):
        declarations = [d["name"] for t in body.get("tools", [])
                        for d in t.get("functionDeclarations", [])
                        if "query_graph" in d.get("name", "")]
        results = [p["functionResponse"] for c in body.get("contents", [])
                   for p in c.get("parts", []) if "functionResponse" in p]
        if any("query_graph" in x.get("name", "") and EDGE in json.dumps(x) for x in results):
            parts = [{"text": "The tool result confirms login() calls authentication()."}]
        elif declarations == ["mcp_syag_query_graph"]:
            parts = [{"functionCall": {"name": declarations[0], "args": {"question": "authentication"}}}]
        else:
            parts = [{"text": "Expected query_graph tool is unavailable."}]
        self.send_body({
            "candidates": [{"content": {"role": "model", "parts": parts},
                            "finishReason": "STOP", "index": 0}],
            "usageMetadata": {"promptTokenCount": 100, "candidatesTokenCount": 20,
                              "totalTokenCount": 120},
            "modelVersion": "gemini-2.5-flash",
        }, sse=stream)

    def droid(self, body):
        names = {t.get("function", {}).get("name") for t in body.get("tools", [])}
        results = [m for m in body.get("messages", []) if m.get("role") == "tool"]
        call = None
        content = None
        if any(EDGE in str(m.get("content", "")) for m in results):
            content = "The real tool result confirms login() calls authentication()."
        elif "syag___query_graph" in names:
            call = {"id": "call_fixture_query", "type": "function",
                    "function": {"name": "syag___query_graph",
                                 "arguments": json.dumps({"question": "authentication"})}}
        elif "ToolSearch" in names:
            call = {"id": "call_fixture_search", "type": "function",
                    "function": {"name": "ToolSearch",
                                 "arguments": json.dumps({"query": "select:syag___query_graph"})}}
        else:
            content = "Expected query_graph tool is unavailable."
        finish = "tool_calls" if call else "stop"
        usage = {"prompt_tokens": 100, "completion_tokens": 20, "total_tokens": 120}
        model = body.get("model", "fixture")
        common = {"id": "chatcmpl-fixture", "created": 1, "model": model}
        if body.get("stream"):
            delta = {"role": "assistant"}
            if call:
                delta["tool_calls"] = [{**call, "index": 0}]
            else:
                delta["content"] = content
            self.send_body([
                {**common, "object": "chat.completion.chunk",
                 "choices": [{"index": 0, "delta": delta, "finish_reason": None}]},
                {**common, "object": "chat.completion.chunk",
                 "choices": [{"index": 0, "delta": {}, "finish_reason": finish}],
                 "usage": usage},
            ], sse=True, openai=True)
        else:
            msg = {"role": "assistant", "content": content}
            if call:
                msg["tool_calls"] = [call]
            self.send_body({**common, "object": "chat.completion",
                            "choices": [{"index": 0, "message": msg, "finish_reason": finish}],
                            "usage": usage})


def run_host(host, root, exe, graph, endpoint):
    home = root / "home"
    project = root / "fixture"
    home.mkdir(parents=True)
    project.mkdir()
    env = safe_env(home)
    subprocess.run(["git", "init", "-q", str(project)], env=env, check=True)
    prompt = "Call only the Syag query_graph tool with question authentication. Quote the calls edge."
    if host == "gemini":
        cfg = home / ".gemini"
        cfg.mkdir()
        (cfg / "settings.json").write_text(json.dumps({
            "security": {"auth": {"selectedType": "gemini-api-key"}},
            "telemetry": {"enabled": False}, "general": {"enableAutoUpdate": False},
            "mcpServers": {"syag": {"command": str(exe), "args": ["--graph", str(graph)],
                                    "includeTools": ["query_graph"]}},
        }), encoding="utf-8")
        env.update(GEMINI_CLI_HOME=str(home), GEMINI_API_KEY="fixture-only",
                   GOOGLE_GEMINI_BASE_URL=endpoint, GEMINI_CLI_START_SESSION_TELEMETRY_ENABLED="false")
        cmd = ["gemini", "--model", "gemini-2.5-flash", "--approval-mode", "default",
               "--allowed-mcp-server-names", "syag", "--allowed-tools", "query_graph",
               "--output-format", "stream-json", "--prompt", prompt]
    else:
        cfg = home / ".factory"
        cfg.mkdir()
        (cfg / "settings.json").write_text(json.dumps({"customModels": [{
            "id": "custom:syag-fixture", "model": "fixture", "displayName": "Syag local contract",
            "baseUrl": endpoint + "/v1", "apiKey": "fixture-only",
            "provider": "generic-chat-completion-api", "maxOutputTokens": 512,
            "contextWindow": 8192,
        }]}), encoding="utf-8")
        (cfg / "mcp.json").write_text(json.dumps({"mcpServers": {"syag": {
            "type": "stdio", "command": str(exe), "args": ["--graph", str(graph)],
            "enabledTools": ["query_graph"], "disabled": False,
        }}}), encoding="utf-8")
        # Only the fixture server can select a tool; it emits ToolSearch and
        # query_graph only. This process-local setting is required by Droid's
        # MCP classification, not a change to existing user configuration.
        cmd = ["droid", "exec", "--model", "custom:syag-fixture", "--auto", "high",
               "--output-format", "stream-json", prompt]
    log = root / "agent.jsonl"
    with log.open("w", encoding="utf-8") as f:
        try:
            rc = subprocess.run(cmd, cwd=project, env=env, stdin=subprocess.DEVNULL,
                                stdout=f, stderr=subprocess.STDOUT, timeout=90).returncode
        except subprocess.TimeoutExpired:
            rc = 124
    events = []
    for line in log.read_text(encoding="utf-8", errors="replace").splitlines():
        try:
            events.append(json.loads(line))
        except ValueError:
            pass
    results = [e for e in events if e.get("type") == "tool_result" and EDGE in json.dumps(e)
               and not e.get("isError") and e.get("status", "success") == "success"]
    return {"exit": rc, "actual_mcp_edge_received": bool(results), "synthetic_model_responses": True}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--syag-mcp", type=Path, required=True)
    p.add_argument("--graph", type=Path, required=True,
                   help="Synthetic graph containing login() -> authentication()")
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--host", choices=["gemini", "droid", "both"], default="gemini")
    p.add_argument("--allow-isolated-droid-contract", action="store_true",
                   help="Permit the isolated high-autonomy scripted contract test (not actual inference).")
    args = p.parse_args()
    hosts = ("gemini", "droid") if args.host == "both" else (args.host,)
    if "droid" in hosts and not args.allow_isolated_droid_contract:
        p.error("Droid contract requires explicit opt-in")
    for host in hosts:
        if not shutil.which(host):
            p.error(f"{host} is not on PATH")
    exe = args.syag_mcp.resolve(strict=True)
    graph = args.graph.resolve(strict=True)
    root = args.output.resolve()
    root.mkdir(parents=True, exist_ok=False)
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), FixtureProvider)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    endpoint = f"http://127.0.0.1:{server.server_port}"
    results = {}
    try:
        for host in hosts:
            results[host] = run_host(host, root / host, exe, graph, endpoint)
            (root / "receipt.json").write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
            print(host, json.dumps(results[host]), flush=True)
    finally:
        server.shutdown()
        server.server_close()
    return 0 if all(x["exit"] == 0 and x["actual_mcp_edge_received"] for x in results.values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())
