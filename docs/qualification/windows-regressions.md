# Windows regression qualification

Status: targeted regression pass, full release qualification pending.

- Base: PR #2, 884e38e863b0bb4d8cb1174395e200a6301ff489.
- Earlier non-serial run at 40ce4ff: 12,353 passed, 17 failed, 20 setup errors, 285 skipped, 5 xfailed. Stopped at failure threshold; not a complete suite.
- Re-run on 884e38e: 321 passed, 16 failed, 25 skipped.
- First Windows test portability fixes: 337 passed, 3 failed, 22 skipped. Remaining failures came from Windows resolving the WSL bash launcher rather than Git Bash.
- Resolved Bash executable via PATH explicitly; subsequent run of the complete code-only update host test file and CDPATH hook regression: 10 passed.
- Path, cache, symlink capability and native plugin subset: 38 passed, 1 skipped.
- Parallel wheel packaging test with two workers: 133 passed. Each worker builds from its own package source copy; no shared setuptools build tree.
- POSIX pathconf tests mock only the path module's platform view rather than mutating global os.name. Memoization checks warm the absolute-path cache before counting getcwd calls because Windows Path.resolve itself may query cwd on a cold path. Symlink test uses the existing explicit capability fixture; this machine lacks the privilege.
- These test results overlap. A clean exact-revision complete suite, including serial tests, and Linux/macOS execution remain necessary.
