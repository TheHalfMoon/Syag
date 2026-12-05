# Syag 0.1.0 release preparation

Status: **candidate, not release-qualified**.

Scope: open-source engine, CLI, MCP and agent integrations. Website, pricing and hosted product are deferred.

## Windows evidence

- Previous PR #1 revision 40ce4ff9a74805251cfe0481e384b648a6ba6bc9: an independently installed wheel extracted, queried and clustered a real local fixture. The non-serial full suite was still incomplete at this checkpoint.
- Release preparation: package version and native plugin manifests synchronized to 0.1.0. Registry-name bootstrap was replaced with the official source URL; native plugins target the release tag, which is not yet published.
- Focused release tests: 162 passed, 4 skipped. Plugin manifest tests: 4 passed.
- XML parser, MCP HTTP authentication and extraction regressions: 480 passed, 9 skipped, 1 expected failure. These are overlapping test sets, not additive totals.
- Bandit medium/high scan: 13 initial findings, 1 remaining medium finding (intentional wildcard-host branch, now guarded by a mandatory key); no high findings or scanner errors in that run.
- Lock updates: filelock 4.2.4 to 4.3.3 and av 18.1.0 to 18.1.1 (the older av was yanked). All-extra dependency sync succeeded.
- Media and backend extras regression: 22 passed after using an isolated temp directory. The initial invocation failed during fixture setup because the default Windows temp directory was inaccessible.
- Final pinned runtime dependency audit for the local Windows/Python environment: no known vulnerabilities reported and no skipped dependencies.
- Candidate wheel and sdist were built before the final dependency updates; must rebuild from the final qualified commit.
- Generated artifact verification: 134 artifacts matched. Workflow YAML parsed successfully; cross-platform jobs have not executed.

## Release gates

- Finish and triage the existing full test suite, then run the complete suite (including serial tests) against the new exact candidate.
- Qualify Windows, macOS and Linux and supported Python versions.
- Independently verify installed artifacts and real agent execution.
- Verify package ownership before PyPI publication. Publication automation remains gated; no release tag or package upload performed.
