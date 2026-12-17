---
name: marketing-experiments
title: "A/B Testing for Marketing: Sample Size and Stop Rules"
description: "One rule set for marketing tests: hypothesis, sample size per arm, run length, stop rule, kill and scale table. Use for A/B, email, ad and growth tests."
license: Apache-2.0
compatibility: "No tools required. Any OS. Produces test plans and verdicts only; runs nothing."
# Campaign name tokens are 1–2 characters, 4+, or three with at least one letter position differing from `for`.
# This rejects a standalone `for` without lookaround (unsupported by Rust regex).
rules:
  - match((?i)\ba/?b\s+tests?\b)
  - match((?i)\bsplit\s+tests?\b)
  - match((?i)\bsample\s+size\b)
  - match((?i)\bstatistical(?:ly)?\s+significan(?:t|ce)\b|\b(?:is|are|was|were)\s+(?:(?:this|that|the|these|those|our)\s+)?(?:results?|lifts?|differences?)\s+significant\s*(?:[?.!]|$))
  - match((?i)\bwhich\s+(?:(?:meta|facebook|instagram|google)\s+)?(?:ad|creative|campaign|variant)s?\s+(?:works?(?:\s+(?:best|better))?|perform(?:s|ed)\s+best|(?:should|do)\s+(?:we|i)\s+(?:scale|pause|keep|kill))\s*(?:[?.!]|$))
  - match((?i)\b(?:scale|pause|kill)\s+(?:(?:this|that|these|those|the|our|winning|losing)\s+)*(?:(?:meta|facebook|instagram|google)\s+)?(?:ads?|creatives?|variants?)(?:\s+(?:tomorrow|today|now|(?:based\s+on|given)\s+(?:the\s+)?(?:(?:latest|current)\s+)?(?:roas|cpa|lift)|or\s+(?:hold|wait(?:\s+for\s+(?:more\s+)?data)?)))?\s*(?:[?.!]|$))
  - match((?i)\b(?:scale|pause|kill)\s+(?:(?:[\w'’-]{1,2}|[\w'’-]{4,}|(?:[^f\W]|['’-])[\w'’-]{2}|f(?:[^o\W]|['’-])[\w'’-]|fo(?:[^r\W]|['’-]))\s+)*campaigns?(?:\s*(?:[?.!,;:]|$)|\s+(?:(?:given|based\s+on|if)\s+[^\s?.!,;:]|(?:tomorrow|today|now|or\s+(?:hold|wait(?:\s+for\s+(?:more\s+)?data)?))\s*(?:[?.!]|$)|(?:after|once|when)\s+[^.!?\n]{0,64}\b(?:(?:attribution\s+window|conversion\s+window|reporting\s+lag)(?:\s+and\s+(?:the\s+)?reporting\s+lag)?\s+(?:closes?|ends?|passes?|(?:has|have)\s+(?:both\s+)?(?:closed|ended|passed|elapsed))|mature\s+conversion\s+data|confidence\s+interval\s+(?:includes?|excludes?|crosses)\s+zero)\s*(?:[?.!]|$))))
  - match((?i)\b(?:scale|pause|kill)\s+(?:(?:meta|facebook|instagram|google)\s+)?(?:creative|variant)\s+(?:[a-z][0-9]*|[0-9]+|[a-z]+[-_][0-9]+)(?:\s+or\s+(?:(?:keep|hold)\s+(?:the\s+)?control|(?:[a-z][0-9]*|[0-9]+|[a-z]+[-_][0-9]+)))?\s*(?:[?.!]|$))
  - match((?i)\b(?:scale|pause|kill)\s+(?:(?:this|that|these|those|the|our|winning|losing)\s+)*(?:(?:meta|facebook|instagram|google)\s+)?(?:ads?|creatives?|variants?)\s+(?:after|once|when|if)\s+[^.!?\n]{0,64}\b(?:(?:attribution\s+window|conversion\s+window|reporting\s+lag)(?:\s+and\s+(?:the\s+)?reporting\s+lag)?\s+(?:closes?|ends?|passes?|(?:has|have)\s+(?:both\s+)?(?:closed|ended|passed|elapsed))|mature\s+conversion\s+data|confidence\s+interval\s+(?:includes?|excludes?|crosses)\s+zero)\s*(?:[?.!]|$))
  - match((?i)\bwhere\s+should\s+(?:(?:we|i)\s+(?:put|move|allocate)\s+)?(?:(?:tomorrow['’]s|the|our)\s+)?ad\s+budget\b|\b(?:move|allocate|shift|split)\s+(?:the\s+|our\s+)?ad\s+budget\b)
---

## Overview

This skill is the single rule set for any marketing test: a subject line, a landing page, an ad creative, an onboarding change. It gives the plan to write before the test starts, the sample size each arm needs, and the rule that ends the test. It plans and judges tests; it does not run them.

## Mental model

Define the decision before counting conversions: compare creatives under the same conditions, estimate incremental lift against no ad, or decide where the next dollar goes. Those are three different questions. Random assignment, useful precision, trustworthy measurement and a stopping rule set in advance matter more than a good-looking point estimate.

## Rules

### Plan before launch

Write these down; a test without all seven is not started.
1. Hypothesis: "Changing X for audience Y will raise metric M".
2. One variable. Two changes in one variant make the result unreadable.
3. Primary metric, one only, closest to money you can measure (click, reply, signup, activation, purchase). Opens do not count: Apple Mail Privacy Protection inflates them.
4. Baseline rate, from the last 4 to 8 weeks.
5. Smallest effect worth acting on (e.g. +20% relative, also shown in percentage points), and guardrails such as contribution margin, refunds or qualified leads.
6. Allocation and unit of randomization (e.g. person), sample size per arm and expected run length.
7. Planned readout and stop rule, including any loss cap; allow for conversion lag. Agree on actions for worthwhile lift, harm and unresolved evidence.

### Sample size per arm

Formula (Lehr's rule, two-sided 5% significance, 80% power): n per arm is about 16 x p x (1 - p) / d^2, where p is the baseline rate and d is the absolute difference you want to detect (p times the relative lift). This is a rough sizing check for equal arms near the baseline; use code or a power calculator matched to the actual allocation, outcome and design for the plan.

| Baseline rate | Detect +20% relative | Detect +50% relative |
|---|---|---|
| 1% | about 39,600 | about 6,300 |
| 2% | about 19,600 | about 3,100 |
| 5% | about 7,600 | about 1,200 |
| 10% | about 3,600 | about 580 |
| 30% | about 930 | about 150 |

Count independent units per arm, e.g. unique randomized visitors or recipients. Repeated impressions from one person are not independent samples. For a 50/50 split, double the per-arm figure for the total.

### Run length and stop rule

- Use a planned sample and duration that cover normal cycles and reporting lag; whole weeks are a heuristic, not a guarantee. For fixed-horizon inference, monitor safety and data quality but do not call a winner on an interim peek; use a valid sequential design if early verdicts are needed.
- Before reading effects, check the observed allocation against the planned split, instrumentation, comparable windows and exposure or audience overlap. Investigate an unexplained assignment mismatch before interpreting a result.
- Compute absolute and relative lift and an interval aligned to the design and randomization unit. Use the agreed decision threshold and guardrails, not observed lift alone. If uncertainty spans effects that would change the action, report what remains unresolved; an interval crossing zero is not proof of a tie. Claim equivalence only with a suitable test against pre-specified practical bounds.
- If a loss cap or deadline ends the test early, state the operational reason and what the data can still support; don't extend it just because the result was disappointing. Plan for multiplicity if testing several variants.

### Low volume

If the table asks for more visitors than the channel delivers in 4 weeks, test a bigger change (price, offer, onboarding redesign, a new angle) so the lift you hope for is +50% or more, or use a proxy metric higher in the funnel and label it as a proxy. Button-color tests at low volume only produce noise.

### Which ad works, and where should the next dollar go?

Check the hard spend ceiling first. At or above it, recommend preventing further delivery and spend now: temporarily pause unless verified enforcement already blocks further spend. Do not assume the ceiling is automatic or resets. Keep measuring the already-exposed cohort through the conversion window and reporting lag; defer the performance verdict, not spend control.

1. Observed performance: compare spend, conversions and net revenue for the same outcome, audience and mature window; reconcile denominators and attribution settings. Label attributed metrics, proxies and missing outcomes. Uneven delivery may select cheaper or higher-intent audiences.
2. Causal effect: a valid randomized A/B test compares the creatives at tested conditions. To say the ad itself added orders versus no ad, use a no-ad holdout (or a credible quasi-experiment with assumptions stated). Platform or tagged orders alone establish neither claim. Report estimate, uncertainty and guardrails.
3. Budget action: show expected marginal net for each viable spend step (incremental outcomes × contribution per outcome before ads − added spend). Compare with no increase, the approved cap and the payback target. Show whether uncertainty crosses break-even; negative expected net is not proof of a loss. If no step clears the guardrail, withhold extra spend, not the base budget unless separate evidence warrants changing it. A causal win at current spend does not prove profit at the next level. Without a credible marginal read, hold or propose a capped test, not a scale-up.

“3× target CPA with zero conversions” can be a loss-cap heuristic if tracking and the conversion window are sound; it is not proof the ad cannot work. Size scaling steps and observation windows to account risk, conversion lag and current platform guidance, not a universal percentage or number of days. A material mid-test change to the treatment or delivery breaks the original comparison; report it separately.

### Email and lifecycle tests

Same table. Split by recipient, not by send time. Measure clicks or conversions, never opens. A list of fewer than 2,000 recipients rarely supports a subject-line test; use the send for your best guess and test the next one.

## Examples

Subject line test, baseline click rate 3%, goal +50%: d = 0.015, n = 16 x 0.0291 / 0.000225, about 2,070 per arm. A list of 4,000 split in two is just short; plan a larger independent sample or accept lower precision. Sending again to the same people does not double the independent sample.

Landing page test, baseline signup 5%, goal +20%: about 7,600 visitors per arm. At 200 visitors a day that is 76 days, so test a larger change instead.

## Output format

For a next-spend recommendation, give all three lines, even when holding:

- Decision: state whether to stop further spend at a binding cap, hold, or take a bounded step. Distinguish the added spend decision from any change to base spend.
- Evidence: show attributed CPA (spend ÷ attributed acquisitions) when calculable, separately from each available marginal net estimate and its uncertainty.
- Review and stop: set the readout after the conversion window and reporting lag for ongoing or proposed steps. If holding on already-mature evidence, name what new mature evidence would reopen the decision. Stop further increases if the contribution guardrail fails; don't delay hard-cap action for maturity.

## Checklist

- Seven plan items written before launch.
- One variable, one primary metric, a baseline from the last 4 to 8 weeks.
- Sample size, unit, stopping rule and conversion lag fit the design.
- Verdict separates observed, causal and scale claims, with uncertainty and guardrails.
- Recommendation names the applicable loss cap, review condition and evidence that would reverse it.

## References

- Lehr's rule: Lehr R, "Sixteen S-squared over D-squared: a relation for crude sample size estimates", Statistics in Medicine 11(8):1099-1102, 1992. https://jhanley.biostat.mcgill.ca/c607/ch07/16_s_sq_over_d_sq.pdf (checked 2026-11-15)
- Microsoft Experimentation Platform: [pre-experiment design](https://www.microsoft.com/en-us/research/articles/patterns-of-trustworthy-experimentation-pre-experiment-stage/) and [post-experiment checks and guardrails](https://www.microsoft.com/en-us/research/articles/patterns-of-trustworthy-experimentation-post-experiment-stage/).
- [Google Ads Conversion Lift](https://support.google.com/google-ads/answer/12003020?hl=en): holdouts and incremental rather than attributed CPA and ROAS.
- [Google Meridian response curves](https://developers.google.com/meridian/docs/basics/roi-mroi-response-curves): average vs. marginal return.
- [Lakens, Equivalence Tests](https://pmc.ncbi.nlm.nih.gov/articles/PMC5502906/): practical bounds and why a non-significant result is not equivalence.
