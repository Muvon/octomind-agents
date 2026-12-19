---
name: launch-directory-research
title: "Compare Startup Directories for Your Product Launch"
description: "Compare similar launches on Product Hunt, Uneed and DevHunt. Use dated listings, reviews and audience fit to decide where to launch your product."
license: Apache-2.0
capabilities: producthunt-research uneed-research devhunt-research
rules:
  - match((?i)\b(product\s?hunt|uneed|dev\s?hunt)\b) match((?i)\b(compare|research|find|search|rankings?|leaderboards?|alternatives?|competitors?|reviews?|trending|launched|recent launches)\b)
  - match((?i)\b(compare|evaluate|research|choose)\b.{0,40}\blaunch (directories|platforms|sites)\b)
---

## Overview

Choose launch channels from evidence about comparable products. A mention of a directory is not a request to submit, vote, contact a maker or buy placement.

## Method

- Start with the product, buyer and category. Search the named directory first; use another only if it provides a relevant comparison.
- Product Hunt: compare product profiles and dated leaderboard entries; read a comment thread to distinguish maker claims from user reactions.
- Uneed: look up comparable products and their reviews; cite the neutral Uneed listing. Disclose featured placement rather than treating it as a quality signal.
- DevHunt: for developer tools, compare recent launches with top launches for a stated period. Skip it when the audience isn't developers.
- If a tool is unavailable (sign-in, quota or missing read-only annotations), use a public listing or label the evidence unavailable. Don't substitute a made-up rank or bypass a quota.

## Checklist

Give the listing links, observation date, relevant audience and one reason for or against each recommended channel. Compare within a directory and time window: votes across sites are not on the same scale and don't establish willingness to pay.
