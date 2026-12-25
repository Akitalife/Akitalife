# UK AI Search repeat panel — live research archive

**Status: collection in progress — 12 of 90 named-model answers recorded on 25 December 2026.** Published by LB Marketing (Agent Brennan), with AI-assisted collection and analysis. This is original descriptive research; it is not peer reviewed, a statement of universal rankings, an evaluation of named companies, or evidence of a causal GEO effect.

## Reproduce the evidence independently

- [Frozen protocol](PROTOCOL.md), [named-model amendment](AMENDMENT-01.md), and [all 90 planned slots](planned-slots.csv). The 30 exact unbranded questions are fixed; no substitutions or cherry-picked reruns.
- [First matched batch](batch-20261225-1022/observations.json) includes six completed, independent consumer Search answers; the [second matched batch](batch-20261225-1200/observations.json) adds six more, with [90-slot coverage](batch-20261225-1200/coverage.csv) and the [reproduced summary](batch-20261225-1200/reproduced-summary.json). The signed-out exploratory runs are separately archived and excluded from the matched design.
- Each completed answer records the visible GPT-6.2 Sol (Instant) label, explicit Web search, signed-in unpersonalized Temporary Chat, UK question intent, time, candidate entities, recommendations separately from other mentions, exact inline hrefs and title-only source-card observations. Actual underlying routing and claim truth are not inferred.
- [Offline reproduction script](reproduce.py) and [regression tests](test_reproduce.py) require Python 3.10+ and no API credentials, third-party dependencies or network access.

From this directory, run:

```bash
python -m unittest -v
python reproduce.py --out reproduced-2026-12-25
```

The script reads the frozen question panel and archived named-model observations, refuses duplicate completed slots or changed prompts, excludes mismatched settings, and writes an independently reproducible coverage ledger, question summary, matched pair table, and JSON summary including SHA-256 hashes of every batch file used. It never overwrites an existing non-empty result directory. Source card titles are excluded from exact hostname metrics; exact hostnames are kept distinct (including www), names are case/whitespace-normalised without inferred aliases, and missing/empty comparisons remain unassessed rather than zero.

**Primary result rule:** the first two completed matched observations for each question (60 answers at minimum across all 30 questions) must exist before reporting the pooled primary overlap summaries. Three repeats per question are planned. Any partial pair-level observations remain descriptive and should not be called final results. No comparisons of the same question exist yet in the first 12 answers.

## How to review this research

Anyone can check the CSVs, rerun the analysis and suggest corrections or independent replications using the same exact questions and clearly identified AI engine/model/settings. Share reproducible evidence or methodology feedback in the [open research review issue](https://github.com/Akitalife/Akitalife/issues/1), or contact info@agentbrennan.com. Please do not post private data or full AI answers.

Related resources: [AI Search Research Lab](https://agentbrennan.com/ai-search-research-lab/), [GEO Confidence Protocol](https://agent-brennan-mcp.onrender.com/platform/research/geo-confidence-protocol), [free GEO Lab](https://agent-brennan-mcp.onrender.com/platform).
