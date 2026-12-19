---
name: aeo-referral-experiment
title: "AEO Referral Experiments"
description: "Designs AEO tests using first-party referral data, untreated cohorts and SEO guardrails. Use to plan a rollout or estimate ChatGPT referral lift."
license: Apache-2.0
rules:
  - match((?i)\b(aeo|geo|answer engine optimization|generative engine optimization|ai search|chatgpt|perplexity|gemini|copilot|answer[ -]engines?)\b) match((?i)\b(referrals?|referrers?|landing sessions?|engaged sessions?)\b) match((?i)\b(analys\w*|analyz\w*|attribut\w*|baseline|compar\w*|estimat\w*|experiments?|growth|lift|measur\w*|rollouts?|test\w*)\b)
  - match((?i)\b(aeo|answer engine optimization|ai search|chatgpt)\b) match((?i)\b(platform (growth|tailwind)|seo guard(rails?)?)\b)
  - match((?i)\b(aeo|answer engine optimization)\b) match((?i)\b(holdouts?|control (groups?|cohorts?|pages)|interrupted time series|placebo (dates?|tests?|breaks?))\b)
  - match((?i)\b(ai|llm|chatgpt|perplexity)\b) match((?i)\b(404s?|not[ -]found)\b) match((?i)\b(logs?|bots?|crawlers?)\b)
---

## Overview

Plan a guarded AEO rollout, turn AI crawler misses into a reviewed opportunity queue, or estimate how much observed referral growth is attributable to a change rather than engine growth. This is a first-party traffic experiment, not a prompt/citation audit or a publishing procedure.

## Mental model

Watanabe and Nakayashiki's Glasp study (arXiv:2606.04362, §§4–7) compared a changed corpus with an untreated cohort on the same domain. Both grew; the treated/control ratio was already trending up. Estimate the change relative to the existing trend, then check how often similar jumps appeared before treatment. Crawls indicate crawler activity, citations indicate appearance in sampled answers, referrals indicate visits and conversions indicate user outcomes. None is a substitute for another.

## Rules

### 1. Freeze the comparison before changing pages

- Specify the engine, page population, intervention or bundle, rollout time, primary outcome, analysis window and SEO stop criteria. Plan an untouched same-domain cohort exposed to similar engine and site changes. Prefer a randomized holdout among eligible pages, stratified by page type, baseline referrals and organic exposure when practical. Use a comparable untreated cohort and a controlled interrupted time series for an already-shipped rollout. Do not choose controls based on outcomes after rollout. Record differences in intent, template, age, crawl exposure and pre-trend.
- Key cohorts by stable canonical content identity, not raw URLs. Keep redirects/aliases with their canonical entity; avoid splitting equivalent pages across arms. Analyze an unchanged set of existing entities separately from new-page expansion. For a randomized rollout, analyze eligible pages by assigned arm even if some changes didn't ship; log actual exposure separately.
- If both arms get a template, canonical or filtering change, record when and what might affect the arms differently. If the control gets the treatment or a sitewide change makes the comparison unusable, treat the traffic result as descriptive unless another credible comparison is available.

### 2. Build the intervention queue without risking working pages

| Candidate | Gate and recommended action |
|---|---|
| Duplicate URL patterns | Confirm equivalent content and a viable canonical target. Plan canonical/redirect/internal-link changes with QA for status, indexability and tracking; record the mapping before rollout. |
| Repeated AI crawler 404s | Use authorized, redacted logs. Distinguish verified bots from self-declared user agents; remove scans, junk and duplicates, then group recurring misses by intent and entity. First find existing coverage or routing defects. Propose a new page only for a distinct, corroborated user need with enough original evidence. Crawler frequency prioritizes review; it is not human search volume. |
| Eligible existing page | Prioritize review using verified crawl activity and genuine user relevance. When intent is a question, test a matching question title and a standalone two-to-three-sentence lead: direct answer, descriptive opener, material qualifier and evidence. Preserve deeper context on the page. |
| Meaningful Google clicks, conversions or critical page | Protect from rewriting; define the trailing window and thresholds before assignment. Missing inputs mean unknown, not zero. |
| Neither organic nor AI signals | The paper used unpublishing as part of its bundle. In practice recommend review only: check data coverage, other channels, links, obligations and replacement value. Never remove pages from this experiment procedure. |

Log every approved change and untouched holdout. Separate interventions into arms if the goal is to identify which tactic works; a bundle estimates only the combined outcome.

### 3. Prepare first-party evidence

- Count engine-specific landing sessions from an authorized analytics export; pin the session source rule and channel attribution definition. Report engaged sessions separately using the same filters. Use server logs for verified crawl, 404 and rollout evidence; bots are not referral sessions. Use a named Search Console report for search clicks and impressions plus indexation evidence (index report, inspection or equivalent) for SEO guardrails.
- Produce a weekly table with timezone, week boundaries, cohort, outcome, counts, eligible page counts and any missingness or policy changes. Retain original exports and use one aggregation path for both arms; compare like periods, flag partial weeks and reconcile any aggregation discrepancy. Preserve a zero count only if observed; mark missing data and do not compute log-ratios when either count is missing or nonpositive, or the denominator is unstable. State the estimable window. Redact personal data; keep raw logs in authorized storage.

### 4. Estimate lift and challenge it

1. Report the raw changes for treatment and control, then their ratio of growth as descriptive context. The primary observational estimate fits weekly log(treated/control) as a segmented time series with time, a post-rollout indicator and weeks since rollout for post weeks; the exponentiated indicator coefficient is the immediate level multiplier, not slope or end-state growth. The design cancels platform growth only insofar as it affects both arms proportionally. Inspect pre-trends, seasonality, rollout dates and residuals.
2. Use serial-correlation-aware intervals (the paper used Newey–West HAC with lag 4; justify a lag for the series). Run placebo break dates in untreated time and compare their absolute log-level shifts with the real break. Publish eligible dates, minimum segment sizes, fit rule and empirical tail fraction. If the baseline is too short, report limited inference; a small regression p-value does not overrule similar placebo breaks.
3. Check engaged sessions, spike exclusion, baseline and rollout boundaries, and plausible alternative controls. Treat measurement-policy breaks as possible unequal effects, not automatically canceled noise. For an end-state ratio, use a dependence-preserving interval such as moving-block bootstrap and label it separately. For a randomized holdout, use assigned-arm estimates with uncertainty at the assignment unit rather than treating sessions or page-weeks as independent assignments.
4. Evaluate organic clicks, impressions, indexation and any declared conversions independently of referral lift, against appropriate comparison trends and the pre-set stop rules. Report magnitude and uncertainty; stable impressions alone do not prove indexation, and failure to detect harm is not proof of safety. If guardrails fail, recommend holding or rolling back through the responsible owner. No traffic estimate without usable data; no causal claim from an uncontrolled before/after.

Save a plan or readout as `aeo-referrals-[slug]-[YYYY-MM-DD].md` in the working directory, using the record in `references/field-method.md`. If exports or a computation tool are unavailable, deliver the plan, data request and unverified items, not invented coefficients.

## Examples

- Treated referrals grew 6.1× and untreated referrals grew 3.5×. Their growth ratio is about 1.75×; it is not the intervention effect because the ratio was already rising. The paper's trend-adjusted level estimate was 1.82× (95% CI 1.31–2.54; HAC p=0.001), but placebo p=0.16 makes it suggestive, not conclusive.
- Logs show repeated verified 404s for aliases of a covered question. Route readers to the existing canonical page after checking the defect; don't create a new page per alias or claim prompt demand.

## Checklist

- [ ] Named engine, source rules, stable cohort keys, untreated comparison and exact rollout recorded; legacy and new-page effects separated where possible.
- [ ] Protected pages, review queue and stop criteria documented; crawls, citations, referrals and conversions not conflated.
- [ ] Raw growth, adjusted effect, interval, placebo and sensitivities distinguished; weak controls, pre-trends and measurement changes disclosed.
- [ ] Organic and indexation results reported separately; no per-tactic, universal uplift or safety claim from the Glasp bundle.

## Composition / References

`references/field-method.md` maps the study's results to operational decisions, gives an analysis specification and supplies a reusable report record.
