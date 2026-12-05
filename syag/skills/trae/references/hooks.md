# syag reference: commit hook and native AGENTS.md integration

Load this when the user asked to install the post-commit hook or wire syag into a project's AGENTS.md.

## For git commit hook

Install a post-commit hook that auto-rebuilds the graph after every commit. No background process needed - triggers once per commit, works with any editor.

```bash
syag hook install    # install
syag hook uninstall  # remove
syag hook status     # check
```

After every `git commit`, the hook detects which code files changed (via `git diff HEAD~1`), re-runs AST extraction on those files, and rebuilds `graph.json` and `GRAPH_REPORT.md`. Doc/image changes are ignored by the hook - run `/syag --update` manually for those.

If a post-commit hook already exists, syag appends to it rather than replacing it.

---

## For native AGENTS.md integration (Trae)

Run once per project to make syag always-on in Trae sessions:

```bash
syag trae install       # or: syag trae-cn install
```

This writes a `## syag` section to the local `AGENTS.md` that instructs Trae to check the graph before answering codebase questions and rebuild it after code changes. No manual `/syag` needed in future sessions.

> **Note:** Unlike Claude Code, Trae does NOT support PreToolUse hooks. The AGENTS.md rules are the always-on mechanism — there is no automatic graph rebuild on tool use. Run `/syag --update` manually after code changes if the graph needs refreshing.

```bash
syag trae uninstall     # or: syag trae-cn uninstall   # remove the section
```
