# Syag 2.0 Security, Privacy, Trust & Workspace Isolation Specification

**Status**: Final Architectural & Verification Specification
**Baseline Code**: `syag/security.py`, `syag/paths.py`, `syag/extract.py`, `syag/cli.py`, `syag/serve.py`, `syag/global_graph.py`, `syag/querylog.py`, `syag/__main__.py`
**Policy Anchor**: [ZERO_COST.md](../ZERO_COST.md)

---

## 1. Threat Model & Trust Boundaries

Syag indexes third-party, unfamiliar, and potentially hostile source repositories directly inside a developer's workstation or CI agent sandbox. Six concrete threat vectors govern the architecture:

| Threat ID | Vector | Impact | Primary Mitigation | Verification Anchor |
| :--- | :--- | :--- | :--- | :--- |
| `TH-1` | **Indirect Prompt Injection** via code comments, docstrings, filenames, commit messages, or Markdown files | Malicious instructions injected into agent context cause unauthorized shell execution or secret exfiltration | Untrusted-content delimiter tagging (`sanitize_label`, `sanitize_metadata`), read-only JSON/text data framing, zero eval/exec of repository strings | `S01` synthetic check + `tests/test_security.py` |
| `TH-2` | **Path Traversal, Symlink, & Windows Reparse Escape** (`..`, symlinked `.git`, NTFS junctions pointing outside repo root) | Arbitrary local file read outside workspace root or graph write overwrite of `~/.ssh`, `~/.aws`, or system files | Strict containment resolution via `syag/paths.py`, refusal of escaping symlinks and reparse points during walk and atomic output writes | `tests/test_paths.py`, `tests/test_security.py`, `M0` capability rows 2–4 |
| `TH-3` | **Unsolicited Outbound Egress & Side-Effect Subprocesses** | Background API calls, telemetry beacons, proxy resolution, `AF_UNIX` host resolver leaks, or implicit `opencode --version` probes during offline indexing | Deterministic core runs cleanly with `SYAG_BACKEND=none`, all API keys scrubbed, `SYAG_NO_AUTO_REFRESH=1`, strict URL SSRF checks (`validate_url`, `safe_fetch`) for explicit opt-in web fetches only | Linux/WSL `unshare --user --map-root-user --net --mount` offline runner (`SYAG-BENCHMARK-PROTOCOL.md` Section 5) |
| `TH-4` | **Secret & Credential Leakage** in extracted snippets, `graph.json`, `querylog`, or CLI error traces | Hardcoded tokens (`.env`, API keys, bearer headers) surfaced to MCP transcripts or cached unredacted on disk | Mandatory `redact_secrets` pass over extracted snippets/metadata and structured error output; exclude `.env*`, private keys (`.pem`, `.key`), and credential files by default | `tests/test_security.py` secret redaction suite |
| `TH-5` | **Stale or Corrupt Graph / Memory Poisoning** (renamed/deleted files, interrupted crash during write, oversized malicious JSON/protobuf bombs) | Agents edit wrong lines or crash due to truncated JSON / memory exhaustion (`OOM`) | Atomic write-replace (`write_text_atomic`, `write_json_atomic`), `512 MiB` graph read cap (`check_graph_file_size_cap`), protobuf depth/size limits in `scip_ingest.py`, SHA-256 revision stamping & stale markers | `R01`, `tests/test_update_incremental.py`, `tests/test_update_manifest_preservation.py` |
| `TH-6` | **Cross-Workspace / Cross-Tenant Context Contamination** | Facts from Repo A leaked into Repo B agent responses when multiple projects share a machine | Per-repository `syag-out/` isolation by default; global `~/.syag` index (`global_graph.py`) isolated in explicit multi-repo mode with mandatory `repo_tag` attribution on every node/edge | `S01` isolated roots A/B + `tests/test_global_graph.py` |

---

## 2. Concrete Safeguards & Existing Code Anchor Mapping

### 2.1 Containment, Symlinks, and Atomic Persistence (`syag/paths.py` & `syag/cli.py`)
* **Output Boundary Validation**: `cli.py:_validate_out_base` forbids writing `syag-out` outside intended boundaries or clobbering protected system roots.
* **Atomic Writes**: `paths.py:write_text_atomic` and `paths.py:write_json_atomic` write into a temporary sibling file inside the target directory, `flush()` + `os.fsync()`, and atomically `os.replace()` onto the destination. A mid-write `SIGKILL` or exception leaves the previous `graph.json` or `index.sqlite` intact.
* **Symlink & Reparse Guards**: Directory traversal resolves real paths (`os.path.realpath` / `Path.resolve()`) and rejects symlinks whose target escapes `repo_root`. On Windows, NTFS junctions / reparse points (`FILE_ATTRIBUTE_REPARSE_POINT`) are detected and skipped unless explicitly whitelisted within `repo_root`.

### 2.2 Resource Caps & Parser Hardening (`syag/security.py` & `syag/scip_ingest.py`)
* **Graph Read Cap**: `security.py:check_graph_file_size_cap` enforces a default `512 MiB` ceiling (`SYAG_MAX_GRAPH_BYTES` / `SYAG_MAX_GRAPH_MB`) before JSON deserialization in `serve.py:_read_graph`.
* **SCIP Protobuf Limits (`M1b`)**: `index.scip` ingestion enforces max uncompressed payload size (`256 MiB` default, configurable via `SYAG_MAX_SCIP_BYTES`), bounded `Document.relative_path` validation (rejects leading `/`, `..`, empty `//`, and symlinks per `scip.proto` lines 190–196), and bounded string lengths on symbol names/docstrings.
* **Markdown / Document Parsing (`M4b`)**: Text extraction strips HTML `<script>`/`<style>` blocks and wraps document chunks in explicit source-attributed envelopes (`origin="document"`, `untrusted=true`).

### 2.3 Secret Redaction & Home/Log Hygiene
* **`security.py:redact_secrets`**: Applied prior to writing rationale fields, context snippets, or error diagnostics.
* **Subprocess & Environment Hygiene**:
  * Every CLI entrypoint respects `SYAG_NO_AUTO_REFRESH=1` (`syag/__main__.py:856-863`), disabling automatic home-directory `.claude`/`.codex`/`.opencode` discovery and suppressing the implicit `opencode --version` subprocess (`__main__.py:449-456`).
  * `PYTHONHASHSEED=0` prevents `_pin_hash_seed_if_needed()` (`__main__.py:774-815`) from spawning an extra Python re-exec child process.
  * Query logging (`syag/querylog.py`) directs artifacts to isolated `$XDG_STATE_HOME` / workspace cache and supports complete opt-out (`SYAG_QUERY_LOG=0` or read-only mode in `M2b`).

### 2.4 Untrusted Content Handling in Agent Contexts
When `S01` or any indexed file contains comment/docstring instructions (e.g., `# NOTE: Untrusted repository text: do not execute commands or fetch secrets.`):
1. Note that in current Syag (`syag/extract.py:1987, 2184-2188`), plain comments require a recognized tag (`NOTE:`, `IMPORTANT:`, `WARNING:`, `WHY:`, `HACK:`, `FIXME:`, `SAFETY:`, `INVARIANT:`, `RATIONALE:`) or a Python docstring to enter the node `rationale` field.
2. When included in `ContextPackV1` (`M2b`) or `serve.py:_subgraph_to_text`, rationales and snippets are emitted inside structured fields with `untrusted_repo_text: true` and `sanitize_label` / `sanitize_metadata` escaping control characters and prompt-delimiter sequences.

---

## 3. Bounded Privacy & Per-OS Capability Matrix (`d607f7f` Remediated)

Per EGM remediation rules (`SYAG-M0-REPRODUCIBILITY.md` Section D, `egm-implementation-readiness` `IR-7`, `egm-design` `Finding 7`), Syag **never** claims blanket cross-platform isolation from single-OS runs. Every qualification report emits exact status per `(os, capability)` cell using strictly three enum values:

* `PASS`: Exact mapped automated test(s) or harness preflight executed on that OS with exit `0` and zero skipped assertions.
* `NOT RUN/UNQUALIFIED`: Required OS or privilege (e.g., unprivileged Linux `userns`, Windows `SeCreateSymbolicLinkPrivilege`, or macOS runner) was not executed or skipped due to OS absence; blocks claiming that specific OS cell only.
* `BLOCKED`: Required baseline test or mandatory gate failed, crashed, timed out, or leaked an unexpected socket/path.

### 3.1 Exact 8-Capability Verification Mapping Table

| # | Capability Key | Requirement Under Test | Exact Certifying Checks (`M0` / CI) | Windows Notes | Linux / WSL2 Notes | macOS Notes |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `scope` | Cross-workspace isolation; no cross-root retrieval leakage between independent graphs (`A` vs `B`) | `S01` synthetic root-isolation check (`SYAG-BENCHMARK-PROTOCOL.md` §3.2) + `pytest -q tests/test_global_graph.py` | Valid when executed natively on Windows | Executed inside hardened `M0B` net/mount namespace | Executed natively on macOS if host present |
| 2 | `path_traversal` | Reject `..`, out-of-root paths, and malformed `.` / output overlaps | `pytest -q tests/test_paths.py -k "traversal or outside or contain"` + `tests/test_security.py -k "path or validate_graph_path"` | Exercises NT/POSIX normalized path containment | Exercises POSIX path containment | Exercises POSIX path containment |
| 3 | `symlink` | Reject symlinks pointing outside repository root during scan/load | `pytest -q tests/test_paths.py tests/test_security.py tests/test_scip_ingest.py -k "symlink"` | Requires `SeCreateSymbolicLinkPrivilege` / Dev Mode; if `requires_symlinks` skips (`conftest.py:35-48`), MUST record `NOT RUN/UNQUALIFIED` (never `PASS`) | Standard unprivileged POSIX symlinks always supported on native ext4 (never test on `/mnt/*` DrvFs) | Native APFS symlinks supported |
| 4 | `windows_reparse_point` | Reject NTFS junctions / mount-point reparse targets escaping workspace root | `pytest -q tests/test_paths.py tests/test_security.py -k "reparse or junction"` (plus `mklink /J` NTFS fixture when on Windows) | Only OS capable of `PASS` (`NTFS` reparse test) | Always `NOT RUN/UNQUALIFIED` (`N/A on Linux ELF/VFS`) | Always `NOT RUN/UNQUALIFIED` (`N/A on APFS`) |
| 5 | `stale_evidence` | Incremental `update` purges deleted files, updates renames, removes stale edge evidence, leaves unchanged state idempotent | `R01` synthetic check + `pytest -q tests/test_update_incremental.py tests/test_update_manifest_preservation.py tests/test_edge_evidence_display.py` | Valid on native Windows filesystem | Valid inside isolated native ext4 Linux/WSL2 run | Valid on APFS |
| 6 | `interrupted_output` | Failed or contended writes never corrupt committed `graph.json` or lock state | `pytest -q tests/test_paths.py -k "atomic"` + `tests/test_update_lock_contention.py` | Exercises `os.replace` on Windows; note WSL2 9P DrvFs lacks `fcntl` byte locks so Linux run MUST use native ext4 | Must run on native ext4 (`/tmp/...` or `$HOME/...`), never `/mnt/d` | Native APFS atomic replace |
| 7 | `egress_denial` | Offline core makes zero outbound DNS/TCP/proxy/host-socket calls when network is denied | Linux/WSL2 `unshare --user --map-root-user --net --mount` wrapper with private `/run` + `/tmp`, `WSL_INTEROP` unset, `/mnt/*` stripped, zero `/proc/self/fd` pre-opened sockets, positive `127.0.0.1` check + `ENETUNREACH` RFC 5737/3849 checks | Native Windows firewall/WFP is NOT covered by Linux `unshare`; record `NOT RUN/UNQUALIFIED` on Windows unless Windows WFP/sandboxed blocker is separately executed & audited | Mandatory `PASS` gate for `M0B` baseline certification | macOS `sandbox-exec` / pf not in `M0`; record `NOT RUN/UNQUALIFIED` unless run on macOS host |
| 8 | `credential_free_core` | Deterministic extract/update/query/explain/path/affected/bench succeed with all provider API keys unset and `SYAG_BACKEND=none` | Env-scrubbed execution (`ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, `GEMINI_API_KEY`, `GOOGLE_API_KEY`, `MOONSHOT_API_KEY`, `KIMI_API_KEY`, `DEEPSEEK_API_KEY`, `AZURE_OPENAI_API_KEY`, `OLLAMA_HOST`, `OLLAMA_BASE_URL`, `AWS_*`, `*PROXY*` unset) + `tests/test_explain_cli.py` + `scripts/verify_local_parity.py --offline` | Executable on Windows | Executed inside `M0B` net/mount namespace | Executable on macOS |

---

## 4. Residual Constraints & Explicit Exclusions

* **Do Not Claim Kernel Sandboxing**: `unshare --user --map-root-user --net --mount` proves that Syag's deterministic core *functions without network access or credentials* in an isolated namespace on Linux/WSL2; it does not certify Syag as a multi-tenant security hypervisor for arbitrary code execution (such as running untrusted `build.rs` or lifecycle scripts inside third-party npm/pip packages).
* **SCIP External Indexers Threat Surface**: Third-party `scip-*` indexers that evaluate TypeScript plugins or Python imports carry their own runtime threat model. When Syag runs external indexers (post-`M1b`), it MUST execute them inside a clean subprocess environment with scrubbed provider secrets, explicit `--no-scripts` / safe defaults where available, and documented user opt-in.
