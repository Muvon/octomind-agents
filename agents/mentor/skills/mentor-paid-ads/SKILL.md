---
name: mentor-paid-ads
title: "Google Ads Not Working: Why Paid Ads Bring No Sales"
description: "Finds why paid ads bring no sales and whether ads can pay for this product. Use when running or planning ads with no results, or when unsure how ads work."
license: Apache-2.0
rules:
  - match((?i)\b(ads?|advertis\w+|campaigns?|ppc|cpc|cpa|roas)\b.{0,60}\b(not\s+working|nothing|no\s+(sales|results?|conversions|leads|clicks)|wast\w+|losing|too\s+expensive|doesn'?t\s+work)\b)
  - match((?i)\b(google|meta|facebook|instagram|tiktok|linkedin|reddit|twitter)\s+ads?\b)
  - match((?i)\b(run(ning)?|ran|start(ing|ed)?|try(ing)?|tried|launch(ing|ed)?)\s+(paid\s+)?(ads|advertising)\b)
---

## Overview

Use when money went into ads and little came back, or before the first campaign. Produce the step where the campaign breaks, or the finding that ads cannot pay at this price.

## Mental model

An ad buys attention at a price. It pays only when the steps after the click turn enough of that attention into money: the right person sees it, clicks, stays on the page, accepts the offer, pays, and leaves a margin. Ads multiply an offer that already sells; they rarely rescue one that does not. A conversion is the action the campaign is paid to produce, such as a purchase or a sign-up. With only a handful of conversions, chance explains the result as well as any setting does, and no conclusion can be drawn.

## Rules

1. Do the arithmetic before judging the campaign. Allowed cost per customer is what one customer is worth in margin. Expected cost per customer is the cost of a click divided by the share of visitors who buy. If the expected cost is above the allowed cost at realistic rates, ads cannot work at this price. Say so.
2. Check tracking first. Confirm that a purchase or sign-up is recorded and credited to the ad by making one yourself. With broken tracking every other number is wrong.
3. Check volume. Work out how many clicks the budget bought and how many conversions that implies at typical rates. Look up the platform's current guidance instead of quoting thresholds from memory. Google, for example, recommends judging a target cost per conversion over 30 days with at least 30 conversions (help page as of December 2026).
4. Find the first step that breaks:

| Observation | Break |
|---|---|
| Few impressions | Budget, bid, an audience that is too narrow, or a rejected ad |
| Impressions, few clicks | The message or the audience is wrong |
| Clicks, visitors leave at once | The page does not match the ad's promise, or loads slowly |
| Visitors stay, do not buy | The offer, the price, trust, or people who were not looking to buy |
| Sales, at a loss | The economics: price, repeat purchase, or a cheaper channel |

5. Separate intent. Search ads reach people who are already looking. Social and display ads interrupt people who were not. A product nobody searches for needs a smaller first step than a purchase.
6. Change one thing per test and leave it running long enough to collect conversions, so that the result can be traced to that change. What resets automated bidding differs by platform and changes over time: Google states that edits to budget, target and creative do not trigger its learning status (2026). Read the platform's current page before advising.
7. If the offer has never sold through any channel, stop spending and go to `mentor-demand-validation`.
8. Judge by cost per paying customer, not by clicks, likes or impressions.

## Examples

- "I spent a small budget and got 40 clicks and no sales." When one or two visitors in a hundred buy, 40 clicks imply one sale or none. Nothing was tested. Either fund a test large enough to read, or use a channel that needs no budget.
- "Lots of clicks, nobody signs up." The break is after the click. Compare the ad's promise with the first screen of the page before touching the audience.

## Checklist

- [ ] Allowed and expected cost per customer computed?
- [ ] Tracking confirmed with a test conversion?
- [ ] Volume compared with the platform's current guidance, with its URL?
- [ ] First broken step named from the numbers?
- [ ] Next test changes one thing and has a cap?

## Composition / References

- Run `mentor-expectation-check` for typical rates and `mentor-next-experiment` for the cap and stop rule.
- [Google Ads Help: about Target CPA bidding and how to evaluate it](https://support.google.com/google-ads/answer/6268632?hl=en)
- [Google Ads Help: about Smart Bidding learning](https://support.google.com/google-ads/answer/13020501?hl=en)
