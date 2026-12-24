# UK AI Search Visibility Index · expanded December baseline

**LB Marketing Research | Panel v2 | 24 December 2026 | descriptive exploratory release**

The original 23 December [three-question pilot](../../2026-12/README.md) remains intact. This extension fixes 30 unbranded UK buyer questions across six sectors before collecting evidence ([frozen question panel](../questions.csv), commit fee1d621a617087db1a21322ba4ca561a8a24948). It is not a commercial league table and does not measure the causal effect of GEO.

## Findings

- 30/30 completed host-web-retrieval questions, five URLs in displayed result order per question: 150 URL slots, 121 distinct recorded hostnames, 145 distinct hostname/path pairs.
- Within individual question samples, 22 of 150 URL slots repeated a hostname already present for that question (14.7%). This is not the same as the 29 repeated slots across the whole panel.
- In one backpack question, all five returned links came from one hostname. That is an observed concentration in retrieval, not evidence the retailer was recommended or verified as meeting the requirement.
- Original three-question matched exploratory retest: 15 web links, 13 hostnames (previous day 12); 7 exact URLs and 6 hostnames shared with 23 December. One next-day observation is not a monthly trend.
- Separate consumer AI pilot: 3 completed answers of 90 planned slots (Google AI Mode 2; ChatGPT Search 1), 2 attempted but unverified, 85 not run. Perplexity required sign-in and the second ChatGPT answer could not be inspected after a browser timeout. No paid API used; no additional cost. These three answers are not representative of the 90-slot panel.
- For the identical EV question the two completed answers each presented eleven candidate providers when local suggestions are included. Google grouped providers; the signed-out ChatGPT answer included Reading/Berkshire options and singled out three candidates for comparison. Session modes differ. The Google answer exposed 13 related result cards with external URLs; the ChatGPT answer provided six inline business destination links, not a comparable citation-card count.

## Download and reproduce

- [Question bank](../questions.csv)
- [150 observed web-retrieval URL slots](web-retrieval.csv)
- [90-slot AI answer coverage ledger](answer-observations.csv)
- [Observed AI answer destination links by type](answer-links.csv)
- [Offline reproduction and validation script](reproduce.py); use `python reproduce.py` from this folder after downloading the panel directory.
- [Machine-readable summary](summary.json)

## Measurement policy

Web retrieval: one exact question per host web-search call, five first ordinary search-result URLs in returned presentation order, preserving repeat hosts and URL query strings. No other result surfaces, advertisements, images or video cards counted. Hostname means exact lower-case URL hostname; no eTLD+1 or corporate entity merging. Path count ignores query and fragment but preserves observed path spelling. URLs were observed in retrieval, not independently tested for HTTP success or relevance. Their order is not an organic Google ranking or a generated AI citation.

Consumer answer evidence: one fresh question per consumer session; record platform, context, capture date/time window, named provider options, explicit final recommendations if any, other mentions and visible URLs. Source-card URLs and inline destination URLs are separate and may overlap; a link is not proof a claim was supported. Product/map buttons without external URLs are labelled separately. No answer text, private session identifiers or ad click URLs are republished. We did not independently verify vendors' claims, prices or geographical coverage. An unavailable or unrun slot is never treated as an observed absence. Only matched completed prompts, surfaces and comparable settings may support longitudinal comparisons. Avoid comparing differing account/session modes as though controlled.

Repeat on the 23rd monthly with the frozen panel. Preserve this release and the original 3-question edition. Record free access and coverage; stop at provider limits, never fabricate observations or purchase API credits. If the complete answer panel is unavailable publish a clearly labelled partial snapshot, not a numeric AI ranking. All coverage is output-specific and time-specific. No claim of peer review, market share, ranking guarantees, endorsement or commercial effect. LB Marketing develops GEO software and services; AI assisted collection, calculation and documentation.

Official index: https://agentbrennan.com/ai-search-research-lab/#uk-ai-search-index
