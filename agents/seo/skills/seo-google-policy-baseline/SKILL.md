---
name: seo-google-policy-baseline
title: "Google Search Policy Fact Log"
description: "Dated log of Google Search facts: core and spam updates, site reputation policy, FAQ and HowTo status, AI report, llms.txt. Cite it, don't recall."
license: Apache-2.0
compatibility: "Requires web fetch to re-check the sources below. Snapshot dated 2026-12-02."
capabilities: websearch webfetch
rules:
  - match((?i)\b(core|spam)\s+update\b)
  - match((?i)\bsite\s+reputation\s+(abuse|policy)\b)
  - match((?i)\b(faq|howto|how-to)\s+(rich\s+results?|schema|markup)\b)
  - match((?i)\bllms?\.txt\b)
  - match((?i)\b(generative\s+ai|ai\s+overviews?|ai\s+mode)\s+(report|performance|clicks|impressions)\b)
  - match((?i)\bscaled\s+content\s+abuse\b)
---

## Overview

Use this dated log to check what Google actually announced before writing an audit finding. It covers Google Search, not the behavior of other engines or a forecast of site-specific effects.

## Mental model

Separate a publisher's policy, a rollout event, a report metric and an observation on a site. A date match between a rollout and a traffic change does not identify a cause. Google Search Central, “Google Search's core updates and your website”, describes broad system changes rather than a targeted penalty.

## Rules

House verification method: retrieve the named first-party document by title from its publisher, check its latest notice or dated incident, and record the as-of date, surface, location and limits of the statement. Distinguish policy wording from your interpretation; mark unavailable or conflicting current evidence Unverified.

### Fact log: checked 2026-12-02

| Family | Verified fact and boundary | First-party source to recheck |
|---|---|---|
| Core updates | The March rollout ran March 27–April 8, the May rollout May 21–June 2 and the November rollout November 10–24 (UTC). The entry titled “December 2026 core update” began November 24 and had no end timestamp at this check. Don't infer a targeted site class from these events. | Google Search Status Dashboard, Ranking history and incident feed: use the incident's actual begin/end, not an end date inferred from rounded duration. |
| Spam updates | 2026 reported windows (UTC): March 24–25, June 24–26, August 18–21 and September 24–October 8. A rollout announcement is not evidence that Google added a policy or that a particular page violated one. | Google Search Status Dashboard, Ranking, incident entries named March, June, August and September 2026 spam update; Search Central, Spam policies for Google web search. |
| Site reputation | The policy concerns third-party content published mainly to take advantage of the host's ranking signals, not all third-party work. From August 30, 2026 the manual-action impact does not apply to results for searchers inside the EEA; the affected section may be evaluated independently. Outside the EEA the action affects the relevant portion, not the whole site. Owners are still notified. | Search Central, Spam policies, “Site reputation policy”; Search Central blog, August 28, 2026 update to the site reputation policy. Geography is the searcher's, not the publisher's. |
| FAQ and HowTo | Google stopped showing FAQ rich results May 7, 2026 and removed their documentation June 15. HowTo rich results stopped on desktop September 13, 2023 after the mobile removal. Don't report missing either as lost Google rich-result eligibility. Recheck any other type independently. | Search Central documentation updates, May 8 and June 15, 2026; Search Central blog, “Changes to HowTo and FAQ rich results”, September 14, 2023 update; current Search Central structured data search gallery. |
| Search Console AI measurement | Dedicated generative AI reports announced June 3, 2026, worldwide rollout noted August 31. The announcement documents impressions in Search and Discover, with pages, countries, dates and (Search only) devices. These data remain in the overall performance report. Don't sum overlapping views or infer a prompt-level click from an impression. | Search Central blog, June 3, 2026, “Introducing Search Generative AI performance reports in Search Console”; Search Central, AI features and your website, performance section. Verify current dimensions before reporting. |
| AI feature eligibility | A supporting link in Google's AI features requires a page indexed and eligible to appear with a snippet. No special structured data, Markdown or chunking is required; Google Search ignores llms.txt. Eligibility does not guarantee selection, and this says nothing about other engines. | Search Central, AI features and your website; Optimizing your website for generative AI features on Google Search; documentation updates, June 15, 2026. |
| Scaled content and doorways | The test for scaled content abuse is large-scale creation primarily to manipulate rankings rather than help people, regardless of how content is made. Doorways target similar queries to funnel people to less useful intermediate destinations. Don't diagnose either from page count, AI use or a shared template alone. | Search Central, Spam policies for Google web search, “Scaled content abuse” and “Doorway abuse”. |
| Link spam | Buying or selling links for ranking purposes, excessive exchanges and automated link creation are examples. Advertising or sponsorship links are permitted if qualified with rel="sponsored" or rel="nofollow". Don't call every paid placement a violation. | Search Central, Spam policies for Google web search, “Link spam”. |

## Examples

- “An EEA publisher is exempt” → “Check where the searcher is; the regional distinction concerns the effect of a manual action.”
- “A November traffic dip proves a core-update penalty” → “The dates overlap. Check the site's affected pages, queries and other changes before proposing a cause.”

## Checklist

House reporting gate: attach source name and date to each policy finding; preserve platform, region, feature and report scope. If the question is about the current rollout or current feature availability, refresh the live source or explicitly limit the answer to the dated snapshot.

## Composition / References

Use the named incident, policy section or feature announcement in each row as the lookup key. Apply this log when auditing content, technical eligibility, links or a measured traffic drop; it is not an article-drafting procedure.
