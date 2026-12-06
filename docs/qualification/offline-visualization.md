# Offline visualization qualification

Base: 6012be2aa4c0818c874c8ed96f1ff7cd9c98d650.

Both visualization exports embed pinned unmodified JavaScript bytes as data URLs, with original upstream license texts in the package and exported document. The asset loader verifies SHA-256 and fails closed instead of using a CDN fallback.

| Bundle | Source npm package | SHA-256 |
| --- | --- | --- |
| vis-network standalone UMD | vis-network@9.1.6 | 576bb887733eb01bb52ee75b90ef46d818454de5fddb5b616fb8a298d307ca12 |
| Mermaid browser bundle | mermaid@11.17.2 | 581ed7d74bd9048d0e3a91363927d72ef22942d7722546b27f7cc29e35390eb8 |

The vis-network bundle also exactly matches the previous SRI SHA-384 pin. Mermaid formerly used a floating major-version CDN URL; the new copy is pinned to the specific version shown above. Original npm package tarball SHA-256:
- vis-network-9.1.6.tgz: e1f3b42f6c9c8ce2596a8e343db3f47012fe2b2c6983fa60b41a976a287da0b2
- mermaid-11.17.2.tgz: 6ad2f42c3fc26bbf9e45cbb6d11898972573ea52b33a5f4ff51952899f950ffd

## Real browser test

Microsoft Edge, isolated temporary profile, cache disabled, offline network emulation plus explicit HTTP/HTTPS blocking. Fresh two-file local code fixture: 4 nodes, 5 edges. Graph canvas rendered, four nodes were present and search returned add(). Call-flow page rendered two SVG diagrams and initialized both zoom/pan wrappers. No page HTTP/HTTPS requests or JavaScript exceptions observed. Browser process closed. Exit 0.

Example output size: graph.html 975,165 bytes; callflow.html 4,782,620 bytes. The larger standalone files are the tradeoff for no runtime CDN dependency. This tests the source branch, not yet a rebuilt installed wheel. Full export/packaging regression, separate JavaScript dependency/license audit, macOS testing and exact final revision qualification remain required. User-requested website work is deferred.


## Security revision

The original offline implementation at 6c99fea passed 265 export/packaging tests and the browser smoke. The npm audit of a separately resolved dependency tree found four entries (two low, two moderate, including two transitive advisory roots). Upgraded to the following exact upstream browser bundles:

- vis-network 9.1.13: beb41e4d2f0a4119fb3b96112c57fab570002a8cdb5c9eb5993202d28d4ae736
- Mermaid 12.4.1: 9b5293fd4b93ee841010d1089147c585d2a29a7f9605070d2a0d8d3c32f90820

Npm audit on the newly resolved lock: zero reported vulnerabilities, 124 dependencies. This is a dependency-tree audit, not an independent inventory of every bundled upstream component. The pinned vis-network tooltip implementation still sends string titles to innerText; a regression test guards this boundary.

Patched revision: 269 export/packaging regression tests passed. Real isolated Edge with offline network emulation and blocked HTTP/HTTPS: four graph nodes, working search, two rendered Mermaid SVG diagrams with enhanced controls, zero external page requests, zero JS exceptions. The new bundles supersede the original pins and the earlier 6c99fea build. Final installed-wheel qualification remains required.

- vis-network-9.1.13.tgz SHA-256: fd4e583f3b21616de514291a622eae366926e720fd951cbc0fe458ea039df0bc
- mermaid-12.4.1.tgz SHA-256: 451500a73f3f24f6c973ba489dd12cdefa393511d14c3425037b5ba022a34dd6

## D3 tree renderer and combined audit

D3 7.9.0 is now bundled without a CDN fallback. Verified npm tarball SHA-512 integrity and JavaScript SHA-256 f2094bbf6141b359722c4fe454eb6c4b0f0e42cc10cc7af921fc158fceb86539; original ISC license retained. On the source branch the tree, breakout, vendor and packaging tests passed (171). Isolated Edge with offline network emulation: 5 expanded nodes, 3 collapsed, 3 reset, zero page HTTP requests and JavaScript exceptions. The combined pinned npm dependency-tree audit (D3, Mermaid and vis-network) reports zero known vulnerabilities, 124 total dependencies. It is not an exact component-level SBOM of the prebuilt bundles.
