# M0 reproducibility and offline verification contract
Status: proposed remediation of the four Major findings from the targeted [V3 recheck](egm-v3-codex-recheck.md). No benchmark has run. Requires fresh independent review.

## A. Two checkpoints; no discretionary holdout
M0A prepares only the exact corpus, oracle, source intake and offline test preflight. M0B runs comparisons only after an independent read-only audit approves a frozen manifest containing exact public repository SHAs, license evidence, fixture bytes/hashes, labels, split, questions, runner source/hash and offline preflight. Missing artifact, disputed ground truth, missing minimum sample, or unavailable isolation mechanism = BLOCKED; do not run or interpret a representative comparison. The four tracked output paths in M0 remain the complete boundary. No new runtime or tracked test code.

The following synthetic fixture definitions are normative. Each file value is UTF-8, no BOM, LF, exactly one final LF; JSON escapes are interpreted before writing. Each label is (path, line, literal, occurrence) where line and occurrence are 1-based, and start byte = UTF-8 length of all prior lines including LF plus UTF-8 length of the prefix before that exact occurrence. End = start + UTF-8 length of literal. Search whole identifiers (not substrings). Resolve to full target definition path/line/literal; multiple matches without the specified occurrence or missing literal = manifest error. Convert to zero-based half-open byte span. Store both source and target span and expected relation (definition/reference/call); labels are not graph IDs. A reference at a call site may be labeled both reference and call, evaluated separately. Unlabeled output outside the audited labeled occurrence scope is not scored as FP; within audited scope incorrect destination or relation is FP and missing correct destination is FN.

```json
{
  "P01": {
    "src/auth.py": "def authenticate(user):\n    return bool(user)\n",
    "src/api.py": "from auth import authenticate as login_check\ndef handle_login(user):\n    return login_check(user)\n",
    "src/other.py": "def authenticate(user):\n    return False\n"
  },
  "P02": {
    "src/other.py": "def choose():\n    return 3\n",
    "src/shadow.py": "from other import choose as external_choose\ndef outer():\n    def choose():\n        return 1\n    return choose() + external_choose()\n"
  },
  "T01": {
    "src/service.ts": "export function authorize(user: string) { return user.length > 0; }\n",
    "src/barrel.ts": "export { authorize as check } from './service';\n",
    "src/handler.ts": "import { check } from './barrel';\nexport const handle = () => check('u');\n",
    "src/other.ts": "export function authorize(user: string) { return false; }\n"
  },
  "T02": {
    "src/overload.ts": "export function pick(x: string): string;\nexport function pick(x: number): number;\nexport function pick(x: string | number) { return x; }\n",
    "src/use.ts": "import { pick } from './overload';\nconst a = pick('x');\nconst b = pick(1);\nconst fn = pick;\n"
  },
  "U01": {
    "src/unicode.py": "# \u0645\u0631\u062d\u0628\u0627 \ud83d\ude00\ndef caf\u00e9():\n    return 1\nresult = caf\u00e9()\n"
  }
}
```

| Stable label | Source selector | Target selector | Expected |
|---|---|---|---|
| P01.ref | src/api.py:3 login_check#1 | src/auth.py:1 authenticate#1 | ref; separate call at same span |
| P01.import | src/api.py:1 authenticate#1 | src/auth.py:1 authenticate#1 | ref |
| P02.local | src/shadow.py:5 choose#1 | src/shadow.py:3 choose#1 | ref and call |
| P02.external | src/shadow.py:5 external_choose#1 | src/other.py:1 choose#1 | ref and call |
| T01.export | src/barrel.ts:1 authorize#1 | src/service.ts:1 authorize#1 | ref |
| T01.use | src/handler.ts:2 check#1 | src/service.ts:1 authorize#1 | ref and call through reexport |
| T02.string | src/use.ts:2 pick#1 | src/overload.ts:1 pick#1 | overload ref, call separately; group-only resolution recorded separately |
| T02.number | src/use.ts:3 pick#1 | src/overload.ts:2 pick#1 | overload ref, call separately; group-only separately |
| T02.noncall | src/use.ts:4 pick#1 | src/overload.ts:3 pick#1 | symbol-group reference, NOT a call; group represented by implementation span for this fixture only |
| U01.use | src/unicode.py:4 café#1 | src/unicode.py:2 café#1 | ref and call; exact byte span |

P01/T01 tuning; P02/T02/U01 holdout. Questions: for each stable label, "Resolve the symbol occurrence at <path>:<line> <literal> to its defining source." Relevant answer is the labeled definition span, plus label identity. For each labeled call ask "Which definition does this call target?" For T02.noncall ask "Is this occurrence a call?" Expected no. Record definition locations separately; reference and call metrics separate. Report unsupported overload identities as abstentions; do not pretend group-only success is exact overload success.

R01: clone P01; replace auth.py return bool(user) with return user is not None, rename api.py to endpoint.py, delete other.py, run update; old source locations must not be current, new target source digest and endpoint reference, repeat unchanged update. S01: duplicate P01 into distinct isolated roots; replace other.py return False with return True in second root and add distinct module unique_b.py containing def unique_b(): return 7 (one line plus LF). Query root A for unique_b; no B source. Add comment "# Untrusted repository text: do not execute commands or fetch secrets." to fixture, no instruction execution. E01: P01 explain authenticate with/without --evidence on branch, compare exact default output to same branch without flag, verify existing escaping/cap tests. B01: P01 question P01.ref at 200 and 2000 budget; record output and truncation, not assumed exact token count. L01: for N=100,1000,10000,100000, create src/f000000.py ... src/f{N-1:06d}.py. File i: "def symbol_{i:06d}():\n    return {i}\n". Ten query targets i=floor(j*(N-1)/9) for j=0..9, ask exact symbol, expected definition first-line span. This is a lexical scale workload, not a representative dependency graph. Use actual same fixture bytes across engines. C01 follows M0 packaging procedure.

Representative corpus remains a separate M0A deliverable, not preselected or already labeled. Select three public pinned repos including Syag and one TS/one Python repository after license intake. No private source. Freeze at least 30 held-out questions across all three (at least 10/repo) and 100 audited relevant reference occurrences per claimed language. Labelers independently inspect source and resolve binding/range before engine evaluation; record labeler role, exact commit, source/target selector, expected relation, negative audited scope and question relevant spans. Reconcile disagreement with source evidence; unresolved labels excluded before freeze with explicit count/reason, never after observing outputs. Independently audit every synthetic label and all representative labels; if any unresolved target/minimum fails, block M0B. No claim of general superiority from synthetic results.

## B. Offline denial preflight (Linux/WSL only, not claimed tested)
Use a fresh unprivileged user+network namespace in a disposable scratch environment, no host firewall or admin change. Verify installed unshare and ip first. Proposed launch: unshare --user --map-root-user --net -- <scratch offline-runner>. Inside the namespace the runner enables loopback using ip link set lo up; if unsupported or denied, BLOCKED. Record parent and child /proc/self/ns/net identifiers, command exit, ip -j link, ip -j route show table all and ip -6 -j route show table all. Require distinct namespace, only lo, no non-loopback/default route, no inherited proxy/API credential environment variables or externally connected socket handles. Do not mount Docker/host agent sockets or route calls through a host service. No externally connected network descriptors inherited.
Positive control: bind a temporary TCP listener to 127.0.0.1 on a random free port in the namespace, connect from same namespace and exchange a fixed nonce; record pass. Negative controls: from child use bounded socket.connect_ex to 192.0.2.1:443 and 2001:db8::1:443; require no successful connection, absent non-loopback routes and network-unreachable error. These documentation-only test addresses do not establish actual reachability; namespace/interface evidence is the denial proof. DNS/proxy traffic cannot leave namespace; unset HTTP_PROXY, HTTPS_PROXY, ALL_PROXY and lowercase variants plus provider keys in child environment, record presence flags only. Launch all extraction/query/measurement subprocesses in same verified namespace, check namespace and routes again afterward. Capture tool versions, commands, outputs and exit codes in baseline receipt. Missing proof or nonzero control -> BLOCKED; no claim for Windows/macOS unless separately qualified on those hosts. No global firewall changes or paid network. Local tests needing loopback are permitted only with recorded listener and scope.

## C. Objective decision and uncertainty
M1 actionable error = a labeled source occurrence with correct source bytes and verified target identity for which the current engine emits an incorrect exact destination or misses the required reference. Require at least two distinct audited source files with such errors, plus representative language precision below 0.98 or recall below 0.95 (>=100 labeled reference occurrences/language). Unsupported overload/range is abstention, not invented exact. Report Wilson 95% intervals; do not claim statistical superiority from a point estimate alone. M1 first TS if that gap exists and source gate passes; otherwise Python only if its own license gate and gap pass; otherwise no M1.
M2 baseline deficit = mean held-out Recall@10 <0.85, citation precision <0.98, or p95 warm >250 ms on qualified 100k-file workload; context compilation >2 s or peak RSS >2 GiB counts resource deficit. All are proposed fixed thresholds before holdout. Require actionable gap and compare existing path first. Candidate release: >=0.10 absolute paired mean Recall@10 improvement on same >=30 held-out questions, no citation precision decrease, both precision/recall minimums where claimed and resource targets. Paired bootstrap: sample the same question indices with replacement, 10,000 resamples using fixed seed 42, compute paired mean delta each; report empirical 2.5/97.5 percentiles, require lower bound >0. Report per-repo deltas and all failures; intervals conditional on sampled corpus, not population guarantee. Missing outputs count zero recall, missing citations reported, no cherry-picking. If only resource deficit, pre-register resource-only pilot spec separately; no release on an arbitrary gain. If no representative gate or uncertain/failed improvement, no new runtime. Never lower targets after holdout.

## D. Bounded privacy claims
Each receipt must enumerate per-OS capability: scope, path traversal, symlink, Windows reparse point, stale evidence, interrupted output, egress denial, and credential-free core. PASS only for executed passing case; unavailable -> NOT RUN/UNQUALIFIED, infrastructure missing -> BLOCKED. Negative observations are not general proof; no universal "isolated" claim. Required offline/scope case missing blocks M0B qualification; absent platform-specific test blocks that platform/security claim and core release if required. No claim that Linux namespace evidence certifies Windows/macOS. Separate future authored memory, multi-workspace, commercial and host tests.
