# syag reference: GitHub clone and cross-repo merge

Load this when the user passed one or more `https://github.com/...` URLs, or named several local subfolders to merge into one graph.

### Step 0 - Clone GitHub repo(s) (only if a GitHub URL was given)

**Single repo:**
```bash
LOCAL_PATH=$(syag clone <github-url> [--branch <branch>])
# Use LOCAL_PATH as the target for all subsequent steps
```

**Multiple repos (cross-repo graph):**
```bash
# Clone each repo, run the full pipeline on each, then merge
syag clone <url1>   # → ~/.syag/repos/<owner1>/<repo1>
syag clone <url2>   # → ~/.syag/repos/<owner2>/<repo2>
# Run /syag on each local path to produce their graph.json files
# Then merge:
syag merge-graphs \
  ~/.syag/repos/<owner1>/<repo1>/syag-out/graph.json \
  ~/.syag/repos/<owner2>/<repo2>/syag-out/graph.json \
  --out syag-out/cross-repo-graph.json
```

Syag clones into `~/.syag/repos/<owner>/<repo>` and reuses existing clones on repeat runs. Each node in the merged graph carries a `repo` attribute so you can filter by origin.

**Multiple local subfolders (monorepo or multi-service layout):**

The skill pipeline writes all intermediate and final outputs to `syag-out/` in the current working directory. Running the skill on each subfolder separately will clobber the same output dir. Instead, use the CLI directly for each subfolder — it places `syag-out/` *inside* the scanned path:

```bash
syag extract ./core/     # → ./core/syag-out/graph.json
syag extract ./service/  # → ./service/syag-out/graph.json
syag extract ./platform/ # → ./platform/syag-out/graph.json
# Add --backend gemini|kimi|openai|deepseek|claude-cli depending on which API key you have set

# Then merge at the project root:
syag merge-graphs \
  ./core/syag-out/graph.json \
  ./service/syag-out/graph.json \
  ./platform/syag-out/graph.json \
  --out syag-out/graph.json
```

Once `syag-out/graph.json` exists, the fast path above takes over: any codebase question runs `syag query` directly on the merged graph — no re-extraction, no size gate.
