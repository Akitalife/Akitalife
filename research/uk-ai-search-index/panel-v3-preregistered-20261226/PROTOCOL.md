# UK AI Search Visibility Index — Panel v3 (preregistered design)

**Frozen 26 December 2026 · LB Marketing / Agent Brennan GEO Research Lab.**
**Collection status: not started.** This is a design and question panel, not 2,160 observed answers. The 30-question v2 repeat study remains a separate ongoing study; its 12 recorded first-wave answers are not counted here.

## Research questions
1. How stable are the *linked hostnames*, recommended entities and named mentions for the same UK buyer question on the same consumer AI surface across three time windows?
2. How do linked-source composition and observed recommendation sets differ across consumer AI surfaces for a matched question and time window?
3. How much variation occurs between questions and sectors, beyond any single example?

## Frozen sample and quotas
- 240 exact unbranded English buyer questions, 20 in each of 12 predefined sectors (see [question-panel.csv](question-panel.csv)). These are purposively authored, not a probability sample of searches or market share; intent and location vary deliberately. UK relevance is built into the wording. No search-volume weights are assumed.
- Target three *separately identified consumer surfaces*: ChatGPT Search, Google AI Mode and Claude with Web search. Each requires actual authorized access and an identified visible product/model/mode. If a surface cannot be accessed within permitted free usage, mark unavailable, never substitute API output or ordinary web results. No paid usage or account hopping.
- Three repeated observations per question per surface; 240 × 3 × 3 = **2,160 planned answer slots**, 720 per surface. Target three separate windows, with a minimum seven-day interval between waves for a given question/surface. Wave 2 and 3 use exact same text. Do not submit a different prompt after seeing a result.
- **Stage A:** finish the earlier v2 study first (30 questions × three repeats; 60 valid matched answers is the existing reviewer gate). **Stage B:** 240-question panel, progressively fill frozen slots, surface by surface; collect in repeatable batches when free capacity allows. This is a capacity-dependent multi-month target, not a promise of immediate completion.
- Ordinary web retrieval and API-produced answers can be useful auxiliary datasets, but are never counted as consumer-answer observations and are never pooled into this panel.

## Capture and acceptance
Before collecting a surface, commit a settings manifest specifying the visible product and model label (or explicit visible label unavailable, if product offers no model selection), search/grounding mode, locale information actually observed, fresh session method, signed-in status and personalization settings. Maintain comparable settings across waves; model/mode changes create a new stratum and are excluded from matched comparisons until separately preregistered. Actual timestamps and visible settings must accompany every row. Each query is new/independent, with no conversation history or brand-specific context. Collect standard order within waves; alternate order across surface when feasible, recording actual times. Log non-results, unavailable surfaces and quota errors separately; don't delete them. Capture only privacy-safe public evidence and exact visible source URLs; no full answer redistribution, private account details or inferred citations. A completed answer with no visible sources has an empty URL array, whereas sources not assessable are null.

Observation JSON array shape:
```json
[{"study":"v3","question_id":"EC01","question":"<exact frozen question>","surface":"chatgpt-search","wave":1,"status":"completed","utc":"<ISO timestamp>","settings_id":"<frozen manifest ID>","source_urls":["<exact visible inline or linked-source URL>"],"recommended_entities":["<exact recommendations>"],"mentioned_entities":["<exact mentions>"],"source_panel_titles":["<title only, separate from URL evidence>"]}]
```
For unavailable, quota or error use status values unavailable, quota, error, with explanatory reason; no synthetic empty results. Retain source attribution and artifact hash/provenance in each batch. Review names, recommendations and URL extraction by a second human reviewer when available; publish disagreement and correction history. Do not label human review completed unless documented.

## Analysis gates and metrics
- Publish coverage and exclusions at every batch; denominator = *planned* slots. Empty vs missing is explicit. A source URL or name is not proof of a recommendation or claim accuracy. Compare exact normalized hostname (www is distinct), exact case/whitespace-normalized entity strings; no inferred alias consolidation. Title-only records do not count as exact URLs.
- For paired runs: intersection/union (Jaccard) on source hostnames and recommendation sets, shared/new/lost sources, distinct counts, and pair-wise overlap distribution. Empty-empty or unassessed sets are undefined, not perfect overlap. Weight each question equally within the panel; separately report strata, within-question variation and number eligible. Report median, interquartile range and mean on valid comparable pairs, not a universal ranking.
- Cross-platform analysis compares matched questions/waves only; source opportunities and settings may differ. Never call associations causal. Quantify sampling uncertainty *conditional on this curated panel*, e.g. stratified question-level bootstrap with fixed seed and clear denominators; no population-wide confidence claims.
- First headline report for a surface requires >= 2 matched completed observations on every question of the 240-question panel. Partial findings can be released as exploratory only; final 3-wave report aims at all planned slots. Coverage, nonresponse and time windows always travel with charts. No claims about a company's visibility absent direct evidence.
- A later causal study requires a prospectively registered intervention, matched unaffected controls, pre/post windows, treatment randomisation where possible, baseline trend and measurable outcome. Do not interpret this observation panel causally.

## Independence and review
This is industry-funded research by LB Marketing, a commercial GEO provider, not an independent academic institution. Research publication and review are editorially separate from product sales; no purchase is needed to access data or reproduce metrics. Disclose competing interests and AI assistance. Open methods, raw privacy-safe structured evidence, analysis code, exclusions and corrections remain public. External replication, blind validation of a subset and critical review are welcomed through the existing [research review issue](https://github.com/Akitalife/Akitalife/issues/1); no endorsement or review is claimed until independently received. Corrections use dated amendments; this file and questions stay frozen.

**No observations have been collected under this v3 protocol at registration.**
