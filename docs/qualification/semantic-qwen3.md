# Stronger local semantic model comparison

The exact original source and the shipped Syag engine were tested on Windows with local Ollama and Qwen3:4b-instruct, digest 0edcdef34593eac1aa2be9c7d06c432dcf81945adca5eca2f27662c18f168ba0, explicit context 8192 and seed 42. All four actual extraction calls exited successfully. No paid API was used.

| Fixture | Entity labels identical | Directed relation triples identical |
| --- | --- | --- |
| Atlas / Beacon / Cedar | 3/3 | 2/2 |
| Orion / Vega / Lyra | 3/3 | 2/2 |
| Total | 6/6 | 4/4 |

Actual extracted triples in both engines:

- Atlas --calls--> Beacon
- Beacon --writes_to--> Cedar
- Orion Service --calls--> Vega Authentication Service
- Vega Authentication Service --references--> Lyra Configuration Document

The original predeclared relation-alias scorer reported 3/4 for both implementations because it omitted the underscore spelling writes_to. That original result is preserved; inspection confirms the edge is factual and identical in both outputs. This is a separate factual alias review, not a retroactive claim that the original strict scorer passed.

Internal identifiers and optional metadata differ, including rationale and source-location fields. The full JSON payloads are not identical; the verified match is entity labels and directed relation triples on these two synthetic fixtures. See [the complete raw-output receipt](semantic-qwen3-receipt.json). The earlier 3B model discrepancies remain valid evidence. No representative corpus accuracy, universal model determinism, or paid external provider qualification is claimed.

This result supports use of the stronger local model for these tested fixtures, without modifying either implementation or changing the shipped default model.
