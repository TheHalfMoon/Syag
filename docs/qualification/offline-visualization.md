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
