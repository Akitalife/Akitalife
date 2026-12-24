# A practical GEO measurement register
LB Marketing Research | 24 December 2026 | Practitioner guide, version 1.0

## The problem
A single AI-visibility number cannot tell you whether a website was retrieved, a brand was named, a source link was cited, or a real customer visited. Treat these as separate layers of evidence. This guide proposes a reusable workflow, not a claim that a particular ranking tactic works.

## Three sources of evidence
| Layer | Record | Cannot establish |
|---|---|---|
| First-party Google Search Console | AI-feature impressions, clicks and CTR by supported page, date, device and country grouping | Individual AI answer text, AI position, recommendation rate |
| Bing Webmaster Tools AI Performance | Citation activity, page-level patterns, and where available intent, topic and citation share | A fixed ranking, named competitor domains, traffic share |
| Controlled question observations | Exact buyer question, surface, date, observed answer and its links | Market share or actual customer conversion from the sample alone |

Google's 9 December 2026 announcement describes programmatic AI-feature reporting using the Search Analytics API scope `generativeAi` and distinguishes it from traditional overall performance. Its 1 December update describes AI query groups and impression share in the Insights interface, with availability varying by rollout. Microsoft documents citation analytics as observations rather than rankings. See the original sources at the end.

## A weekly method any UK business can use
1. Make a list of six buyer questions where the business could genuinely meet the need: two discovery, two comparison and two specific purchase/service needs. Avoid the brand name when testing organic discovery.
2. Capture the same questions across the same available surfaces. Record time, market, sign-in state and the actual query. Keep web-search link samples separate from generated answers.
3. On each answer record whether the brand is named, whether a link to the website is present, and whether the text actually recommends the company. Where a check cannot be made, mark it unavailable. Do not convert unavailable to zero.
4. Inspect the cited destination. Is the company mentioned the right company? Is the service offered? Does the location match? Does the page support the claim? Set aside links which could not be verified.
5. Separately collect authorised Search Console and Bing Webmaster reports for the same date range. For Google use the verified property and consistent search type; AI reporting is an aggregate, not a fixed rank. Do not compare Google impressions with Bing citation counts as though they were one measure.
6. Record what you changed in your own site, the date, and the reason. Recheck the same questions and time windows. Distinguish an observed change from evidence that your intervention caused it.

## Worked example (illustrative only)
Suppose six questions were planned and five answers were actually available. Two answers named the target brand, one cited its website, and one recommended it. Report: observed brand-mention rate 2/5 (40%), citation rate 1/5 (20%), recommendation rate 1/5 (20%), with one of six queries unavailable. The hypothetical figures are not measured outcomes for any real business.

When a citation shows a different service or an incorrect country, classify the destination mismatch separately. If a website's visibility rises without corresponding useful visits or leads, the commercial decision remains unproven.

## Template
[Download the blank CSV measurement register](geo-measurement-register.csv). The three record types allow a user to keep observation and platform metrics apart in one file. Fill only applicable fields, leave impossible measures blank, use yes/no/unknown for observations, and record missing data in the reason field. Every record can refer to a source URL or user-owned report. No personal customer data or API credentials belong in the register.

## Original source references
- [Google Search Central — 1 Dec 2026 reporting changes](https://developers.google.com/search/blog/2026/12/search-generative-ai-insights)
- [Google Search Central — 9 Dec 2026 Search Console API changes](https://developers.google.com/search/blog/2026/12/search-console-api-ai-platforms)
- [Google Search Central — identifying AI search traffic](https://developers.google.com/search/docs/monitor-debug/identify-google-search-traffic/)
- [Microsoft Bing — citation and topic reporting](https://blogs.bing.com/search/2026/6/New-AI-Visibility-Insights-in-Bing-Webmaster-Tools-Intents-Topics-Citation-Share-Compare/)
- [LB Marketing — original UK source diversity pilot](https://agentbrennan.com/geo-source-diversity-measurement-pilot/)
- [GEO & AI Search Knowledge Library](https://agentbrennan.com/geo-ai-search-knowledge-library/)

This is original practitioner methodology informed by primary platform documentation and LB Marketing's own published research, not a reproduction of another publisher's article. LB Marketing develops commercial GEO products; the register is freely accessible and does not require use of our tools.
