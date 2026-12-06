# PyPI publication runbook

The public GitHub preview is already published at v0.1.0. Its immutable source revision is 874e10ed80b75ebd20a10924c09d23486d56cec2. The package has not been published to PyPI.

## Verified prerequisites and remaining authority

- As checked on 6 December 2026, the public PyPI JSON endpoint for syag returned HTTP 404. This does not establish ownership or reservation of the name.
- The tested Windows environment has no .pypirc, UV_PUBLISH_TOKEN or TWINE_PASSWORD configured. Do not search for or display credentials.
- GitHub Actions are disabled; the repository has no configured pypi environment. No publication approval or account binding has been established.
- The repository already contains the manual, tag-gated publish.yml workflow. Do not enable publishing or change the immutable release tag until account authorization and namespace ownership are verified.

## Preferred one-time account setup

In the authorized PyPI account, open https://pypi.org/manage/account/publishing/ and configure a pending GitHub Trusted Publisher for the new project. If the project has been created since the last check, use its existing project publishing settings instead.

| Field | Value |
| --- | --- |
| PyPI project name | syag |
| GitHub owner | TheHalfMoon |
| Repository | Syag |
| Workflow | publish.yml |
| Environment | pypi |

Official guidance: https://docs.pypi.org/trusted-publishers/creating-a-project-through-oidc/ and https://docs.pypi.org/trusted-publishers/using-a-publisher/.

Complete PyPI account authentication and any required two-factor authentication personally. Never paste an account password, API token, recovery code or one-time code into a chat.

After verifying the account binding, configure the corresponding GitHub environment and release-tag restriction. Review Actions billing and repository settings before enabling the manual publish job. The existing job is guarded by the SYAG_PYPI_PUBLISH_APPROVED repository variable, a release tag and matching package version. The tagged workflow rebuilds distributions; if exact identity with the existing GitHub assets is required, use the direct verified-artifact publication route below instead of silently replacing the release artifacts.

## Exact existing artifacts (alternative direct route)

Download only from the official release:

    https://github.com/TheHalfMoon/Syag/releases/tag/v0.1.0

| Distribution | SHA-256 |
| --- | --- |
| syag-0.1.0-py3-none-any.whl | 82515422ce07156062c86da5dda8c451f94816c3e971c0532333d962e543736d |
| syag-0.1.0.tar.gz | 7e9626790aaf5f1a2bf11921c1b720f273d31990d8604e5ba79d0459771ad6d0 |

Compare both with SHA256SUMS.txt and run Twine metadata validation. If an authorized PyPI account holder chooses direct publication, use a securely configured PyPI credential and the following explicit artifact paths (not a wildcard covering unrelated files):

    python -m twine check syag-0.1.0-py3-none-any.whl syag-0.1.0.tar.gz
    python -m twine upload syag-0.1.0-py3-none-any.whl syag-0.1.0.tar.gz

The second command actually publishes immutable distribution filenames; do not run it before ownership and release approval. Trusted Publishing is preferable for future releases.

## Post-publication acceptance

Read https://pypi.org/pypi/syag/0.1.0/json and compare every artifact filename and digest with the intended release. Install in a newly isolated environment from the official PyPI index and run deterministic extraction, clustering and call-path checks with SYAG_BACKEND=none. Record the resulting metadata and hashes. Until this succeeds, use the official tagged Git source or the verified GitHub wheel instead of an unqualified registry installation.
