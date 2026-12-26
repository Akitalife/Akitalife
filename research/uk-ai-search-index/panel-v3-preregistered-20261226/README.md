# UK AI Search Visibility Index — expanded panel v3

**Preregistered, 26 December 2026. Collection has not started.** The 240 questions are real preselected prompts, not observations. 2,160 is the planned observation quota, not completed results.

- [Protocol, sampling limits, acceptance and analysis rules](PROTOCOL.md)
- [Frozen 240-question CSV](question-panel.csv) and [machine-readable JSON](question-panel.json)
- [Offline analysis engine](analysis-core.mjs), [CLI](analyze.mjs) and [synthetic tests](test-analysis.mjs)

The analysis calculates planned coverage, failure/exclusion logs, same-question overlap, gained/lost hostnames and entities, equal-question-weighted mean/median/IQR, per-sector summaries and conditional stratified bootstrap intervals where coverage supports them. Cross-surface pairs require the same wave/question and capture times no more than seven days apart. It is not a universal search-ranking system. All actual observations will be published separately with settings and dated batch provenance.

Run with Node.js 18+ (no installation beyond Node, network access or API keys):
```
node test-analysis.mjs
node analyze.mjs settings.json observations.json output.json
```
The settings file maps each surface to its frozen settings record containing a unique `settings_id`; no manifest has been fabricated. Observations must conform to the protocol. Output refuses overwrite. The current analysis was exercised against nine synthetic test scenarios only; synthetic data are not study evidence. The [earlier v2 repeat study](../panel-v2/chatgpt-repeat-study-20261224) is active and separate.

Affiliation: LB Marketing / Agent Brennan, a commercial GEO provider. We welcome critical replication and correction through the [research review issue](https://github.com/Akitalife/Akitalife/issues/1). Neither academic independence nor peer review is claimed.