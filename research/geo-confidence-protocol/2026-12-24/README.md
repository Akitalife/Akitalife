# GEO Confidence Protocol: How to Measure AI Search Visibility Without Mistaking Noise for Growth

**Agent Brennan | Research methods note | 24 December 2026**

**A single answer is a snapshot, not a ranking.** A business can appear first in an AI answer this morning and disappear from an otherwise identical question later. GEO practitioners need to measure both whether a business appears and how reliably it appears, then use first-party traffic data to establish whether exposure turns into visits.

This is Agent Brennan's proposed decision-making protocol, supported by published research and official platform documentation. It is not a new market-wide experiment. All example percentages and intervals below are calculated from hypothetical counts, not observed AI rankings.

## What the latest evidence says

A 23 November 2026 preprint by Björn Busch-Geertsema, David Antony Selby and Sebastian Vollmer sampled 60,000 responses across ChatGPT, Gemini and Perplexity, two countries (Germany and the US) and 200 prompts. In that experiment, paired answers to the same prompt differed in their first-listed entity 32% of the time. Seven or eight repeats helped identify a clear leader, but close leaders remained difficult even after further testing. This is external research, not a UK market estimate or guarantee. Ronald Sielinski's 2026 preprint likewise argues that repeated citation sampling is necessary because many apparent differences can fall within measurement noise. [Study 1](https://arxiv.org/abs/2611.30819) · [Study 2](https://arxiv.org/abs/2603.08924).

Google documents related retrieval searches, grounding and corroboration before presenting supporting links. OpenAI explains that prompts can be converted to searches influenced by the conversation, location and personalization. Neither implies a fixed position for a brand. [Google Search Central documentation](https://developers.google.com/search/docs/fundamentals/gen-ai-attribution-factuality) · [OpenAI documentation](https://help.openai.com/en/articles/20001763-chatgpt-search-recommendation-ranking-and-personalization).

## Five evidence signals: keep them separate

1. **Retrieval evidence.** A URL returned by a search system. If it comes from an external web search, label it a proxy; do not infer what the AI engine retrieved.
2. **Mention.** A named entity appears in the answer, including neutral or negative mentions.
3. **Recommendation.** The answer presents the entity as suitable for the buyer's stated need. Record first-listed status only where the answer provides an identifiable ordered set of candidate options.
4. **Citation.** A visible source or link points to a verified destination on the target domain. Record inline links separately from source cards; assess whether each actually supports the claim. The peer-reviewed 2023 study by Liu, Zhang and Liang distinguishes citation coverage from factual support. [ACL paper](https://aclanthology.org/2023.findings-emnlp.467/).
5. **Visit.** A click or observed landing-page visit is separate from citations and recommendations.

These signals are not a mandatory funnel: an AI may recommend a brand without citing its website, or cite a page without recommending the business.

## The repeatable test

- Freeze a panel of buyer questions in advance, including the exact wording and target brand/domain aliases. Include unbranded questions.
- For each question and engine, use the actual consumer search mode rather than a general model answer or third-party retrieval proxy. Start independent fresh conversations; in ChatGPT use Temporary Chat and, if offered, Unpersonalized mode. Record the mode, visible model label, timestamp, locale intent, account and personalization state; record unknowns as unknown. Do not claim physical location was controlled if it was not.
- Begin with eight completed repeated answers per question and engine. This is our practical starting budget, not a statistically guaranteed sample size. Spread repetitions over at least two collection windows. Log blocked, timed-out and unavailable attempts; keep collection coverage separate from measured outcomes.
- Reuse the frozen prompts in later monitoring. When investigating a website change, include matched untreated comparison pages or businesses, document unrelated platform or site changes, measure before and after under the same observed conditions, and avoid claiming causation without a stronger design.

## What to calculate

Report each metric per question and engine. Any target brand or domain is counted once per answer, even if repeated:

- Mention rate = answers mentioning the brand / completed answers where the mention could be assessed.
- Recommendation rate = answers recommending the brand / completed answers where recommendation could be assessed.
- First-listed rate = answers first-listing the brand as a recommendation / completed answers with an assessable ordered candidate list. Also publish eligible and excluded answer counts.
- Target-domain citation rate = completed answers with at least one verified citation/link to the target domain / completed answers with assessable citation evidence. Treat unavailable or unresolved evidence as unknown rather than absent.
- Collection coverage = completed attempts / planned attempts.

For response-list stability, calculate mean pairwise Jaccard overlap of unique recommended-entity sets: |A ∩ B| / |A ∪ B|. Exclude pairs where both sets are empty or cannot be assessed, and report excluded pairs. The metric ignores order, so a high overlap does not establish first-position stability. Do not combine engines into one fictitious universal rank.

## Why sample size matters

Illustrative arithmetic, not measured results. With eight eligible observations the 95% Wilson score intervals are wide:

| Example successes | Rate | Illustrative 95% Wilson interval |
|---|---:|---:|
| 0 of 8 | 0% | 0.0–32.4% |
| 3 of 8 | 37.5% | 13.7–69.4% |
| 6 of 8 | 75% | 40.9–92.9% |
| 8 of 8 | 100% | 67.6–100.0% |

Even 8/8 observed recommendations does not establish that a brand always wins. The Wilson interval assumes an approximately independent, stable Bernoulli sampling process; caching, shared platform changes or time drift can violate that. Treat small-sample intervals as an indicative check, not a guarantee of population-level inference. Repeat across prompts and windows before declaring growth. [NIST confidence interval reference](https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm).

## UK measurement: validate visits separately

Google's December 2026 documentation explains that eligible organic clicks from UK users in its generative search features can carry the landing-page parameter `googsrc=ai-uk`. Site owners can filter for this key/value in analytics or request logs provided redirects retain it. This is only a subset of visits, not all AI Search traffic or proof of a specific prompt. Google's December Search Console update also announces AI-generated-feature clicks, CTR and a gradually rolling out grouped-query visibility report; check whether the relevant report exists for your verified property. Keep actually reported impressions and clicks separate from sampled prompt rates and website sessions. [Google UK traffic identification](https://developers.google.com/search/docs/monitor-debug/identify-google-search-traffic) · [December Search Console update](https://developers.google.com/search/blog/2026/12/search-generative-ai-insights).

## Turn the report into action

| Evidence pattern | What to check next |
|---|---|
| Retrieval present, no recommendations | Does the content address the actual buyer requirement and explain relevant factual product or service details? |
| Recommended but uncited | Make supporting facts easy to verify, and check destination accessibility. |
| Cited but seldom recommended | Does the page primarily answer an informational question rather than a transactional one? |
| Wide intervals, poor coverage or unstable lists | Collect more matched observations before redesigning the site or claiming improvement. |
| Exposure but few visits | Inspect actual landing-page proposition, clicks and conversion data before changing content. |

Do not manufacture testimonials, outcomes or ranking guarantees.

## Reproduction worksheet

Use the provided blank CSV files for the planned attempts and links. One row per planned attempt: preserve unrun and unavailable responses; encode assessed binary outcomes as 1/0 and unknown outcomes as blank. `reproduce.py` calculates each metric separately by question and engine, preserving assessability denominators and excluding failed attempts. Citation links are kept in a separate table for auditing. It also reproduces the hypothetical interval examples above with `python reproduce.py --examples`. No API or paid subscription is required.

## Scope and provenance

This original practical synthesis is published by Agent Brennan / LB Marketing. Primary sources checked on 24 December 2026: two explicitly labelled 2026 preprints; a peer-reviewed ACL proceedings paper; official Google, OpenAI and NIST documentation. No proprietary experiment, measured market share or real leaderboard is presented in this methods note. Future UK Index tests can adopt this protocol without altering previously published evidence.


### Worksheet coding notes

The status vocabulary is unrun, completed, timeout, blocked, unavailable or error. Keep every planned slot in the file. Provide unique run_id values and record target_brand and target_domain for each test. Use 1 for observed yes, 0 for assessed no, blank for unassessable; results are not inferred from missing cells. Where a full ordered candidate list is assessable set ordered_list_eligible=1, and only then assess first_listed. Where target-domain citation evidence is fully assessable set citation_assessable=1, and only then set target_domain_cited to 1 or 0. For list-overlap measurement set recommended_entity_set_assessable=1 and record canonicalized entity names separated by | in recommended_entities; leave the list empty for completed responses that contain no recommendations. Non-completed attempts have no outcome values.

In links.csv, use source_card or inline as display_type, position as displayed, actual visible URL, verified destination if inspected, and claim_support as supported, unsupported or unassessed. Verify destinations and claim support separately; the script deliberately does not fetch links or infer evidence. The link file is an audit trail and should agree with the outcome rows.

The script reports null when a denominator is zero; it does not estimate missing answers. Results are grouped by prompt ID and exact wording, engine, surface, target brand and target domain. Keep separate worksheets for materially different collection conditions or periods so their output can be compared without mixing samples. Use --examples only for the explicitly hypothetical calculations.

