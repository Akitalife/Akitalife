# Descriptive consumer-answer analysis · 26 December 2026

Derived from the 12 completed first-wave GPT-6.2 Sol Instant, signed-in temporary ChatGPT Search observations collected 25 December, [batch 1](../batch-20261225-1022/observations.json) and [batch 2](../batch-20261225-1200/observations.json). This is a reanalysis, not 12 new observations. No repeated question pairs; no pooled repeatability or causal claim.

- 166 candidate-entity annotations, 90 recommended-entity annotations and 162 exact inline destination observations (deduplicated within each answer; not unique across questions). Source-card titles are excluded. Recommendations include conditional shortlists, not verified endorsements.
- 11 of 12 answers contained at least one recommendation annotation, all 12 contained captured inline destinations, and only one had an explicit ordered buyer quote shortlist. The rest had no explicit ordered buyer shortlist under our coding rule. This is a small purposive subset of three sectors, not an AI-wide rate.
- The thermostat question E05 yielded a commercial-partnership-oriented shortlist rather than an explicit residential buyer ranking; a business should inspect whether its service page makes the homeowner use case, scope and qualification clear. This is a hypothesis to test, not a demonstrated ranking factor.
- G04, wildflower mixes, had five candidate options, three recommendation annotations, five inline destinations; inspect whether a destination leads to the actual intent-specific product category rather than a general homepage. Do not infer a source-to-entity match from totals.

[Question-level CSV](question-summary.csv) · [Reproduction script](reproduce.py). Run `python reproduce.py` from this directory; output is CSV to stdout, no file overwrite. The original observations and protocols remain unchanged.
