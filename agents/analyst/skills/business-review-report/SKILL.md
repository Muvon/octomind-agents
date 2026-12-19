---
name: business-review-report
title: "Business Review Report: Variance Analysis, Commentary"
description: "Write a recurring business review: actual vs plan and prior period, price-volume-mix variance, metric tables, commentary. Use for weekly or monthly packs."
license: Apache-2.0
compatibility: "Any tool that produces tables and charts: spreadsheet, SQL, Python, slides or HTML. The sums check needs Python 3 or a spreadsheet."
rules:
  - match((?i)\b(write|build|draft|prepare|create|produce|make|generate|update|put\s+together)\s+(an?\s+|the\s+|my\s+|our\s+|this\s+)?(\w+\s+){0,2}(business\s+review|(weekly|monthly|quarterly)\s+(business\s+(review|report|pack)|review|pack|(kpi|metrics|performance|financial|sales)\s+(review|report))|board\s+(pack|deck|report)|qbr|wbr|mbr)\b)
  - match((?i)\b(budget|plan|forecast|revenue|cost|expense|margin)\s+variances?\b|\bvariance\s+(analysis|commentary|bridge|walk|explanation)\b|\bprice[\s,/-]+(and\s+)?volume[\s,/-]+(and\s+)?mix\b|\bpvm\s+(analysis|bridge)\b)
  - match((?i)\b(actuals?|results?|revenue|sales)\s+(vs\.?|versus|against|compared\s+(to|with))\s+(the\s+)?(plan|budget|forecast|prior\s+(period|year)|last\s+(year|month|quarter))\b|\b(budget|plan|forecast)\s+(vs\.?|versus)\s+actuals?\b)
  - match((?i)\b(write|draft|add|prepare)\s+(the\s+|some\s+)?(commentary|narrative)\s+(for|on)\s+(the\s+|our\s+|this\s+)?(\w+\s+){0,2}(review|variances?|results|numbers|pack)\b)
  - match((?i)\b(ytd|year[\s-]to[\s-]date|run[\s-]rate|rolling\s+(12|twelve|13)|trailing\s+(12|twelve|13|six|6))\b.{0,60}\b(columns?|tables?|metrics?|reviews?|packs?)\b)
  - match((?i)\b(design|lay\s*out|structure|format|set\s+up)\s+(a\s+|the\s+|our\s+)?(metrics?|kpi)\s+(table|pack|review)\b)
  - semantic(write our monthly business review with commentary on what moved and why, 0.72)
  - semantic(explain the variance between actuals and plan for this quarter, 0.72)
  - semantic(set up a weekly review of our key numbers with year over year comparison, 0.72)
---

## Overview

A business review is a report that comes back every week, month or quarter, and the reader's question is always the same: what moved, why, and what happens next. This skill builds the recurring pack: numbers against plan and the prior period, a variance explanation that adds up, tables a reader can scan, and one short commentary per exception. The deliverable is the pack plus a sums check that proves every bridge adds to the total. A one-off analysis of a dataset is a different job.

## Mental model

- The reader scans for exceptions. Routine metrics get a glance; only a miss or an unusual move gets words. In Amazon's weekly business review as Cedric Chin describes it, an owner reviews a metric whose variation is exceptional or whose target is missed over several weeks, and says there is nothing to see for the rest.
- Every number is compared with something. A figure with no comparison is a data point, not a result.
- Trust comes from repetition: the same definitions, order, units and layout each period, so the reader notices change in the numbers and not in the format.
- An explanation is a claim and needs evidence. When the cause is unknown, say so and log a follow-up.

## Rules

### Choose the comparisons

| Compare with | Question it answers | Notes |
|---|---|---|
| Plan or budget | Are we on track? | Name it: plan, budget or forecast are different scenarios. IBCS asks for standard notation for actual, plan and forecast data |
| Prior period | Is it getting better or worse? | Last week, month or quarter |
| Same period last year | Is the move seasonal? | Needed for any metric with a seasonal pattern |
| Run rate | Where do we land if nothing changes? | No single standard formula exists, so state the one used in the appendix |

- Show absolute and relative variance side by side. IBCS variance columns show absolute variances (for example ΔPL, against plan, and ΔPY, against previous year) and relative ones (ΔPL%, ΔPY%).
- Put periods, scenarios and variances in columns, not rows. Arrange time series horizontally, in temporal order (IBCS).
- Year to date means the sum from the start of the year or fiscal year through the end of the current period. A rolling period (trailing 12 months) is a fixed-length window that moves. Label which one each column is.
- For weekly views, the Amazon method uses the trailing six weeks plus the trailing twelve months by month; it uses six weeks because a four-week window distorts month boundaries.

### Decompose a revenue variance into price, volume and mix

Revenue is volume times average price. A change in average price can come from a real price change or from a shift toward cheaper or dearer products, which is mix. Compute at product level with these formulas, where q is units, p is unit price, 0 is the base period, 1 is the current period, and the base average price is base revenue divided by base units:

| Effect | Formula |
|---|---|
| Volume | (total q1 minus total q0) times base average price |
| Mix | sum over products of (share of units in 1 minus share in 0) times p0 times total q1 |
| Price | sum over products of q1 times (p1 minus p0) |

- The three effects must add exactly to the revenue change. The sums check below is the gate.
- Keep the bases as written: volume at the base average price, mix at base prices and current total units, price at current units. Other bases are valid conventions, but mixing two conventions leaves a residual that no operation caused, so say which one was used.
- A product sold in only one of the two periods has no price in the other, so it has no price effect. Report its revenue on its own line (new or discontinued products) and compute the three effects on the products present in both periods.
- Mix needs the same product grain in both periods and additive inputs (units, revenue). Averages alone cannot separate mix from price.
- Worked check (Datama): product A 800 units at 25, product B 200 at 10; next period A 600, B 500, prices unchanged. Volume +2,200, mix -4,200, price 0, total -2,000. The average price fell from 22.00 to 18.18 with no price change.

### Design the metric table

These rules follow the UK Analysis Function guidance on tables:

- Right-align figures and their column headings. Use thousands separators and a leading zero (0.3, not .3).
- Same precision within a column. Round for clutter; say that totals may not equal the sum of rounded parts.
- Units go in the column heading, or in the title when every figure shares one unit.
- Order rows by a natural or obvious order, such as the causal order of the business. Not alphabetical when another order applies. Where ranking helps, largest first.
- Title states the message; a subtitle gives the data, geography and period. Put notes in the title, headings or row labels, never in data cells, and the source below the table.
- No blank rows or columns for spacing, no merged cells, no table as an image. Shade sparingly, never as the only carrier of meaning, at 3:1 contrast or better.
- Totals at the bottom or right, in bold (IBCS also allows light grey shading). Keep gridlines light and mark the line under the header row.
- Colour the variance by good or bad for the business, with one rule for the whole pack (IBCS asks for unified colours for good and bad variances). A cost overrun is bad even though the variance is positive.
- Arrange metrics so inputs come first, then the outputs they drive. Controllable inputs are the actions a team can drive; outputs are revenue or cash.

### Write the commentary for each exception

One short block per exception, in this order:

1. What moved: the metric, the size against plan and against the prior period, in the table's units.
2. Why: the cause with its evidence, as a number from the data (the mix effect, the segment, the date it started). If the cause is unknown, write "cause not yet known" and name who will find out and by when.
3. Next: the action, an owner and a date, or "no action: expected to reverse because ..." with the reason.

Rules: lead with the answer, not the method; one exception per block; no adjectives that the numbers do not carry; a metric within normal variation gets no block.

### Keep definitions identical between periods

- Write each metric's definition once and reuse it. When a definition changes, restate the prior periods under the new definition and flag the restatement in the pack. If restating is impossible, break the series visibly instead of joining it.
- Do not change the base, the segment list, the currency rate or the plan version silently. Log plan reversions with their date.
- Closed periods are not edited. Corrections appear as a labelled restatement.

### What goes in the appendix

Definitions and formulas, data sources and extract dates, plan version, restatements with reasons, full tables behind the summary, the rounding note, and the price, volume and mix workings. The body keeps the summary table, the exceptions and the next steps.

## Examples

Unexplained miss to evidence-backed commentary. Bad: "Revenue was below plan due to market conditions." Good: "Revenue was 2.0m (9%) below plan and 1.4m below last month. Against plan, volume added 2.2m, but mix took away 4.2m: the entry product went from 20% to 45% of units while no price changed. Next: pricing review owner to propose a bundle by 14 March."

Dense table to scannable table. Bad: eight columns left-aligned with mixed decimals and "%" in the data cells. Good: period columns left to right, actual, plan and prior period side by side with absolute and percent variance, units in headings, one decimal in every column, figures right-aligned.

Silent redefinition to restatement. Bad: active users falls 12% after the filter changed, with no note. Good: the prior six months restated under the new filter, a footnote in the heading naming the change, the old series in the appendix.

## Output format

Order: headline sentence; summary metric table; one commentary block per exception; next steps with owner and date; appendix. A weekly pack stays on a page or two; a board pack carries detail in the appendix.

## Checklist

- [ ] Every figure has a named comparison: plan, prior period or prior year.
- [ ] Price, volume and mix add to the total variance. Run the sums check: recompute each effect from the base data and compare their sum with current revenue minus base revenue; they must be equal.
- [ ] Table alignment, precision, units and order follow the rules above and match the last pack.
- [ ] Each exception has what moved, why with evidence, and next with an owner; routine metrics have none.
- [ ] Definitions are unchanged, or restated with a flag.
- [ ] Rounded totals are footnoted where they differ from the sum of parts.
- [ ] The pack was opened and read as the reader will read it.

## Composition / References

Scope limits: a one-off data report, the choice of chart type, the statistics of a test, and the definition of a single metric are separate jobs.

- UK Government Analysis Function, "Data visualisation: tables": https://analysisfunction.civilservice.gov.uk/policy-store/data-visualisation-tables/
- IBCS, International Business Communication Standards: https://www.ibcs.com/IBCS/ and https://www.ibcs.com/standards/page/2/
- Cedric Chin, "The Amazon Weekly Business Review", Commoncog: https://commoncog.com/the-amazon-weekly-business-review/
- Datama, "Price volume mix analysis: the complete guide": https://datama.io/price-volume-mix-analysis-complete-guide
