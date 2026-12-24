# UK AI Search Visibility Index — December 2026 pilot

**LB Marketing Research · Edition 01 · observations collected 23 December 2026**

[Read the full research note](https://agentbrennan.com/geo-source-diversity-measurement-pilot/) · [Research Lab and methodology](https://agentbrennan.com/ai-search-research-lab/#uk-ai-search-index)

## Research question

How many distinct publishing hosts are represented in a fixed set of retrieved links? This matters because five returned links need not represent five distinct sources. This is an exploratory web-retrieval study, not a test of generated-answer citations, organic Google positions, company ranking or optimisation impact.

## Data and replication

- [CSV — all 15 original link observations](UK-AI-Search-Index-2026-12.csv)
- [Python script — standard library only](reproduce.py)
- Run `python reproduce.py` from a local copy of this directory. No network request, account, API key or third-party package is required.

| UK buyer question sector | Returned links | Distinct hostnames | Distinct hostname/path pairs |
|---|---:|---:|---:|
| EV charging | 5 | 5 | 5 |
| Peat-free compost | 5 | 4 | 5 |
| Payroll software | 5 | 3 | 4 |
| Total | 15 | 12 | 14 |

Each observation records the exact unbranded question, result order, URL and source host. Hostnames are counted as recorded (not consolidated corporate owners); path counting drops query strings. The 20% repeat-host share describes three repeated slots among the fifteen observations, not an industry-wide estimate.

## Limitations and disclosure

Three questions and one date are not representative of a market. Results can vary by time, personalisation, prompt and platform. A publishing host is not necessarily an independent organisation. No claims of peer review, causation, endorsement or current rankings are made. LB Marketing develops commercial GEO services and software.

## Cite and critique

LB Marketing Research (2026), *Counting Sources, Not Rankings: A UK AI Search Pilot*, research note 01, version 1.0. [Full paper and references](https://agentbrennan.com/geo-source-diversity-measurement-pilot/). Corrections and independent replications are welcome.
