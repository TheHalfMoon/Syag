"""Differential SDK protocol audit using synthetic responses and local sockets only."""

from pathlib import Path
import argparse, os, sys, subprocess, json, threading, http.server, re

parser = argparse.ArgumentParser(
    description="Compare real SDK requests against a synthetic loopback server; no external provider calls."
)
parser.add_argument("--reference-root", type=Path, required=True)
parser.add_argument("--reference-module", required=True)
parser.add_argument("--output", type=Path, required=True)
args = parser.parse_args()
if not re.fullmatch(r"[a-zA-Z_]\w*", args.reference_module):
    parser.error("reference module must be a Python identifier")
root = args.output.resolve()
root.mkdir(parents=True, exist_ok=False)
reference = args.reference_root.resolve()
current = Path(__file__).resolve().parents[1]
prefix = args.reference_module.upper() + "_"
fixture = root / "fixture"
fixture.mkdir()
src = fixture / "architecture.md"
src.write_text("Atlas calls Beacon. Beacon stores records in Cedar.\n", encoding="utf-8")
payload = {
    "nodes": [
        {
            "id": "atlas",
            "label": "Atlas",
            "file_type": "document",
            "source_file": "architecture.md",
        },
        {
            "id": "beacon",
            "label": "Beacon",
            "file_type": "document",
            "source_file": "architecture.md",
        },
    ],
    "edges": [
        {
            "source": "atlas",
            "target": "beacon",
            "relation": "calls",
            "confidence": "EXTRACTED",
            "source_file": "architecture.md",
        }
    ],
    "hyperedges": [],
}
requests = []


class Handler(http.server.BaseHTTPRequestHandler):
    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        requests.append({"path": self.path, "body": body})
        text = json.dumps(payload)
        if self.path.endswith("/api/chat"):
            data = {
                "model": body["model"],
                "message": {"role": "assistant", "content": text},
                "done": True,
                "done_reason": "stop",
                "prompt_eval_count": 20,
                "eval_count": 60,
            }
        elif "/messages" in self.path:
            data = {
                "id": "msg_fixture",
                "type": "message",
                "role": "assistant",
                "model": body["model"],
                "content": [{"type": "text", "text": text}],
                "stop_reason": "end_turn",
                "stop_sequence": None,
                "usage": {"input_tokens": 20, "output_tokens": 30},
            }
        elif self.path.endswith("/converse"):
            data = {
                "output": {"message": {"role": "assistant", "content": [{"text": text}]}},
                "stopReason": "end_turn",
                "usage": {"inputTokens": 20, "outputTokens": 30, "totalTokens": 50},
                "metrics": {"latencyMs": 1},
            }
        else:
            data = {
                "id": "chatcmpl_fixture",
                "object": "chat.completion",
                "created": 1,
                "model": body["model"],
                "choices": [
                    {
                        "index": 0,
                        "message": {"role": "assistant", "content": text},
                        "finish_reason": "stop",
                    }
                ],
                "usage": {"prompt_tokens": 20, "completion_tokens": 30, "total_tokens": 50},
            }
        content = json.dumps(data).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        self.wfile.write(content)

    def log_message(self, *args):
        pass


server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
threading.Thread(target=server.serve_forever, daemon=True).start()
base = f"http://127.0.0.1:{server.server_port}"
probe = root / "probe.py"
probe.write_text(
    """import sys,json,importlib,os,socket
from pathlib import Path
# Block every non-loopback socket in this subprocess, including SDK fallback.
real_connect=socket.socket.connect
def local_connect(self,address):
 if isinstance(address,tuple) and address[0] not in ('127.0.0.1','::1','localhost'):
  raise RuntimeError('Non-loopback connection denied')
 return real_connect(self,address)
socket.socket.connect=local_connect
m=importlib.import_module(sys.argv[1]+'.llm')
p=Path(sys.argv[2]);backend=sys.argv[3]
r=m.extract_files_direct([p],backend=backend,api_key='fixture-only',model='fixture-model',root=p.parent)
assert r.get('nodes') and r.get('edges'),r
print(json.dumps(r,sort_keys=True,ensure_ascii=False))
""",
    encoding="utf-8",
)
env = {
    k: v
    for k, v in os.environ.items()
    if not k.endswith(("_API_KEY", "_TOKEN"))
    and not k.startswith(
        (
            "SYAG_",
            prefix,
            "AWS_",
            "OLLAMA_",
            "ANTHROPIC_",
            "OPENAI_",
            "DEEPSEEK_",
            "GEMINI_",
            "AZURE_",
            "KIMI_",
        )
    )
    and k.lower() not in ("http_proxy", "https_proxy", "all_proxy")
}
env.update(
    PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1", PYTHONHASHSEED="0", NO_PROXY="127.0.0.1,localhost"
)
env.update(
    {
        k: base + "/v1"
        for k in (
            "OPENAI_BASE_URL",
            "GEMINI_BASE_URL",
            "KIMI_BASE_URL",
            "DEEPSEEK_BASE_URL",
            "OLLAMA_BASE_URL",
        )
    }
)
env.update(
    ANTHROPIC_BASE_URL=base,
    AZURE_OPENAI_ENDPOINT=base,
    AWS_ENDPOINT_URL_BEDROCK_RUNTIME=base,
    AWS_ACCESS_KEY_ID="fixture",
    AWS_SECRET_ACCESS_KEY="fixture",
    AWS_DEFAULT_REGION="us-east-1",
    AWS_EC2_METADATA_DISABLED="true",
    SYAG_OLLAMA_NUM_CTX="8192",
    SYAG_OLLAMA_SEED="42",
    SYAG_MAX_RETRIES="0",
    SYAG_API_TIMEOUT="10",
)
env.update(
    {
        prefix + "OLLAMA_NUM_CTX": "8192",
        prefix + "OLLAMA_SEED": "42",
        prefix + "MAX_RETRIES": "0",
        prefix + "API_TIMEOUT": "10",
    }
)


def normalize(value):
    if isinstance(value, dict):
        return {k: normalize(v) for k, v in value.items()}
    if isinstance(value, list):
        return [normalize(v) for v in value]
    if isinstance(value, str):
        # Brand differences in prompts only are expected after the legal rename.
        return (
            value.replace(args.reference_module.upper(), "SYAG")
            .replace(args.reference_module.capitalize(), "Syag")
            .replace(args.reference_module, "syag")
        )
    return value


receipt = {}
try:
    for backend in ("openai", "gemini", "kimi", "deepseek", "ollama", "claude", "azure", "bedrock"):
        pair = []
        for name, repo in [(args.reference_module, reference), ("syag", current)]:
            before = len(requests)
            p = subprocess.run(
                [sys.executable, str(probe), name, str(src), backend],
                cwd=fixture,
                env={**env, "PYTHONPATH": str(repo)},
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=40,
            )
            (root / (name + "-" + backend + ".log")).write_text(
                p.stdout + "\n" + p.stderr, encoding="utf-8"
            )
            records = requests[before:]
            print(name, backend, "exit", p.returncode, "requests", len(records), flush=True)
            if p.returncode != 0 or len(records) != 1:
                print(p.stderr[-1500:], flush=True)
                pair.append(None)
                continue
            (root / (name + "-" + backend + "-wire.json")).write_text(
                json.dumps(records[0], indent=2, ensure_ascii=False), encoding="utf-8"
            )
            pair.append(
                (normalize(records[0]), normalize(json.loads(p.stdout.strip().splitlines()[-1])))
            )
        if all(x is not None for x in pair):
            receipt[backend] = {
                "wire_request_equal": pair[0][0] == pair[1][0],
                "parsed_result_equal": pair[0][1] == pair[1][1],
                "path": pair[1][0]["path"],
                "synthetic_response": True,
            }
        else:
            receipt[backend] = {"qualified": False}
        print(backend, json.dumps(receipt[backend]), flush=True)
        (root / "receipt.json").write_text(json.dumps(receipt, indent=2), encoding="utf-8")
finally:
    server.shutdown()
    server.server_close()
print(
    "WIRE_PARITY",
    sum(
        bool(v.get("wire_request_equal") and v.get("parsed_result_equal")) for v in receipt.values()
    ),
    "of",
    len(receipt),
    flush=True,
)
sys.exit(
    0
    if all(v.get("wire_request_equal") and v.get("parsed_result_equal") for v in receipt.values())
    else 1
)
