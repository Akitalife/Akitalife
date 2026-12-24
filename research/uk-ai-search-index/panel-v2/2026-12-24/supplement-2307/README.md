# UK AI Search Visibility Index — 24 December evening supplement
Collected 24 December 2026, 23:06–23:07 UTC. Published by LB Marketing / Agent Brennan. Supplement to the frozen [30-question panel and baseline](../README.md). The original measurements and archived CSV files have not been overwritten.

## Results
Three more previously unrun question–engine slots were completed in fresh, independent temporary Google AI Mode threads (UK English). Across the original baseline plus this supplement, 6 of 90 planned consumer answer observations have now completed (5 Google AI Mode, 1 ChatGPT Search); 2 were attempted but unavailable, and 82 remain unrun. This is 6.7% collection coverage, not an estimate of market visibility or a ranking. No new unavailable attempts were made in this collection.

| Question ID | Sector | Named commercial/primary options | Related-result cards | Unique inline destinations | Product cards without visible external URL |
|---|---|---:|---:|---:|---:|
| R02 | Consumer retail | 6 | 7 | 7 | 4 |
| S01 | Business software | 12 | 14 | 20 | 0 |
| P01 | Business services | 7 | 7 | 7 | 0 |
| **Total** | | | **28** | **34** | **4** |

The earlier ordinary web-discovery sample for R02 returned five URL slots from one hostname. The new Google AI Mode answer presented six primary providers and several additional repair sources. These are different surfaces and measures; neither result can be used as the other's rank.

## Provenance and limits
- The exact frozen prompts, times, provider options and capture notes are in [answer-observations.csv](answer-observations.csv). Names are entities observed in a generated answer, not verified endorsements, product availability or service claims. Neither the statements in those answers nor the destination pages were independently fact-checked.
- [answer-links.csv](answer-links.csv) has 62 link records: 28 related cards and 34 unique inline destinations (unique within each answer and type). Identical destinations may occur in both types. The records are not 62 independent sources.
- R02 and S01 use 48 **accessibility-tree displayed destination strings**: their scheme and some www prefixes are omitted by the interface; these strings are preserved exactly as displayed, not reconstructed as URLs. P01 uses 14 exact browser-rendered DOM hrefs. The quality column records the distinction. No destination validation or exact-host comparison was done across those two capture methods.
- The four R02 product cards lacked visible external links and are separately counted; no URLs were invented. No private conversation URL, full generated answer or user session identifiers are included.
- This was a manual consumer-surface capture; it does not measure official Google Search rankings or use third-party search retrieval as a substitute. Location and personalization cannot be confirmed fully; results may vary over time.
- Zero additional paid API calls or credits. The December archive remains immutable; later collection should append dated supplements rather than silently replacing observations.

[Reproduce counts](reproduce.py) using Python 3, standard library only: `python reproduce.py`. The complete index panel retains the 90 planned slots across 30 questions and three consumer engines; the earlier baseline has 150 ordinary web retrieval slots, kept separate from the answer panel.
