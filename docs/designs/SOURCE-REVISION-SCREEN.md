# Source revision screening receipt
Date: 2026-12-06. The following public Git remote HEAD revisions and GitHub repository-level SPDX indicators were retrieved using git ls-remote and gh api. These are candidate reference revisions, not approved dependencies. HEAD can move; use the pinned SHA. GitHub SPDX detection is not a substitute for checking exact files, transitive dependencies, notices and model/data terms. No donor code imported.

| Repository | Candidate revision | GitHub SPDX |
|---|---|---|
| Graphify-Labs/graphify | da1245e367935c31d41d6ec99d9d9b6f6f213134 | Apache-2.0 |
| scip-code/scip | 33ef15c491cffeb774409e0fbbe78309fde5afd2 | Apache-2.0 |
| sourcegraph/scip-python | 74d73bd7aa428b4cc1774e3d6b2cc3159aa32573 | NOASSERTION; audit composite license |
| sourcegraph/scip-typescript | a5c1dc2f409da61a18923fa064ab984a4afdbe26 | Apache-2.0 |
| CodeGraphContext/CodeGraphContext | 13453cc2065d3e1da03cbbdf904331ae66fa637f | MIT |
| tobi/qmd | 335195b753096a232a6a0171ec9c1e11f0d51719 | MIT |
| qdrant/fastembed | ac9ab5c0b03a8396418dd3604f25212e85fedbd9 | Apache-2.0 |
| sourcegraph/zoekt | d3b208e5cdb0eb319522b29b777a8bd14905731d | Apache-2.0 |
| BurntSushi/ripgrep | 3e85c6c148fdce38a99ceeb9d2780dc7b03b4a4f | Unlicense (upstream also offers MIT) |
| asg017/sqlite-vec | 04d28bd21773981e2d266bbf6aa4efbd011eb4f6 | Apache-2.0 (upstream distribution indicates MIT OR Apache-2.0) |
| ast-grep/ast-grep | 6af5cdc473fa838039a23a4b43819eaa9a610074 | MIT |
| docling-project/docling | a0bd0155522ad8d058d78a642f65b7fb4335a652 | MIT |
| microsoft/markitdown | 06dd724d5ea980f03a25de87a02f5d25c68addd3 | MIT |
| github/stack-graphs | fcb7705d5b38ae13b3665a9b2c882e5a97243d44 | Apache-2.0 |
| joernio/joern | 2d155909609feda084e6dec930c7d0b6152b9df2 | Apache-2.0 |
| LadybugDB/ladybug | befee31d8e060021befc7544476c4c12e647f47b | MIT |
| nxpatterns/gitnexus | 82007f2e9412009afa3fbd35ea6a5f01cd95a7ce | NOASSERTION; explicit PolyForm Noncommercial, exclude from commercial imports |
| getzep/graphiti | 736cc2a1bf96a375242c94d2642b5ecb1b1fe1e2 | Apache-2.0 |
| mem0ai/mem0 | cae3d8cda89437863e047a311688d7f44cceef60 | Apache-2.0 |
| google/elephant-goldfish-model | e295575105a0877cf5773d315001192d2993b775 | Apache-2.0 |

Additional public sources: https://github.com/getzep/graphiti (bi-temporal graph patterns), https://github.com/mem0ai/mem0 (memory extraction/retrieval reference). Reference first; do not add their server/database/model stacks to default runtime. For SCIP-Python NOASSERTION means no approval for source copy until exact license files reviewed. The current upstream Graphify HEAD license metadata does not retroactively change the license of the earlier authorized snapshot already in Syag.

Source acquisition steps per chosen module: retrieve exact revision; inspect license and notice files, submodules and dependency manifests; identify minimal candidate file paths; compare with existing code; reproduce a narrow fixture; document code-level transfer and license obligations; require owner/maintainer approval when rights are uncertain. Do not treat a product website or README feature as verified local behavior.
