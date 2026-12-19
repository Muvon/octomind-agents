# AEO referral experiment: evidence and report record

Primary source: Keisuke Watanabe and Kazuki Nakayashiki, “Disentangling Answer Engine Optimization from Platform Growth: A Log-Based Natural Experiment on ChatGPT Referral Traffic,” arXiv:2606.04362v1. Section numbers below correspond to that preprint. The operating choices after the evidence table adapt the paper; they are not findings from it.

## What the paper actually estimated

| Source | Observation | What to take from it |
|---|---|---|
| §§3–4 | Glasp treated its YouTube Q&A corpus; the rest of the same domain was untreated but used different page types. The bundle consolidated duplicate URLs, mined AI-bot 404s for new pages, rewrote titles and TLDRs and protected pages already earning Google clicks. | Log the four levers separately even if shipped together. No tactic was isolated, and the study mixed improvement to existing pages with corpus expansion. No universal thresholds were established. |
| §§3, 6.1–6.2 | GA4 sessions whose session source contained `chatgpt`, split by landing path. Jan→partial May: 5.7× sitewide, 6.1× treated, 3.5× untreated, 1.75× ratio of growth (2.48× for engaged sessions). A daily trough-to-peak comparison gave 38.2×. | These are different descriptive quantities. Same-domain growth is a useful proxy for the shared tailwind, not a measured platform-wide growth rate. Use matched calendar coverage and beware spikes. January was around rollout, not a clean untreated baseline. |
| §§5, 6.3–6.5 | 47 weeks, 26 pre and 21 post. The log ratio rose 0.027/week before rollout. The immediate level break was 1.82× (95% HAC CI 1.31–2.54, p=0.001); slope change p=0.53. Engaged-session estimate 2.27×, excluding spike weeks 1.83×, alternative pre-window 2.07×. The late-post/pre-mean ratio 4.85× (block-bootstrap 95% CI 2.63–5.55) includes continuing pre-trend. | Report the level-break multiplier separately from end state and slope. The roughly 1.8–2.3× specification range is not a confidence interval or a forecast. |
| §§6.4, 7 | Pre-period placebo breaks sometimes rivaled the real break (empirical p=0.16). Rollout timing was approximate; cohorts were heterogeneous and unmatched. There could also be spillover to controls. | The result is suggestive, not conclusive. The HAC test and placebo test answer different questions. An on-domain control reduces common shocks; it does not guarantee identification. |
| §§6.6–6.7 | Treated Google clicks fell about 25% vs about 20% sitewide, and treated impressions finished near baseline. A mid-March bot-filter change coincided with a jump in engagement share. | No demonstrated SEO flywheel or clear organic collapse; no formal non-inferiority result. Treat the included sitewide comparison cautiously. Stable impressions are not an independent indexation check. Exposure to a shared filtering change need not imply equal effects on both arms. |
| §9 and Appendix A | The study was not randomized. The authors propose a randomized second-pass holdout and describe indexed aggregates and analysis code; raw counts are withheld. The published result is for one domain and effectively one engine. | Prefer a holdout for the next intervention. Acquire your own inputs. Do not generalize the magnitude to another site, engine or content type. |

## Analysis specification

Freeze eligibility, unit of assignment, cohort keys and treatment timing before exposure. For observational work, plot each series and the pre-period ratio before fitting, and assess whether concurrent events, trends or unequal seasonality would defeat the comparison. Record a rollout window if there is no defensible single date; test justified boundaries or declare the break unidentifiable. For a stratified randomized assignment, lock the strata and primary estimand before looking at outcomes.

For each complete comparable week t, let T and C be treated and control counts for the same named metric. On positive, usable counts, use:

```text
y[t] = ln(T[t] / C[t])
post[t] = 1 if t >= t0, else 0
since[t] = max(0, t - t0)
y[t] = b0 + b1*t + b2*post[t] + b3*since[t] + error[t]

pre trend per week = exp(b1)
immediate level multiplier = exp(b2)
post trend per week = exp(b1 + b3)
95% interval for level = exp(each endpoint of the log-scale interval for b2)
```

A common multiplicative shock divides out; a shock that changes the relative exposure does not. If counts are sparse, prefer a predeclared longer aggregation or a suitable count model with a justified exposure definition; otherwise withhold the estimate. Do not silently add pseudocounts, drop zero weeks or change metrics after seeing results. If page counts change, report whole-arm volume and fixed-entity results distinctly rather than suggesting the whole-arm model is per-page.

Use suitable software to fit and archive the analysis. Plot residuals, record HAC lag and interval method, repeat the specification at plausible placebo dates using only untreated weeks and comparable segment lengths where feasible, and report the candidate count and how many absolute placebo estimates meet or exceed the observed absolute shift. Predeclare date exclusions and any finite-sample correction. Do not describe an observational time placebo as exact randomization inference. Mark inference weak when fit windows differ materially, eligible dates are too few or placebo shifts are comparable. Keep simple growth ratios and bootstrap end-state ratios out of the primary level-break claim. If using logged conversions, define the event and attribution window independently; don't backfill referral visibility from conversion changes.

## Report record

Use only fields supported by evidence. Report numerator, denominator, window and uncertainty alongside every lift claim.

| Block | Required record |
|---|---|
| Decision | Site, engine and surface where known; content scope; intervention; owner; success and guardrail criteria; review date. |
| Cohort register | Canonical content key, URL/aliases, page type, baseline signals, eligibility and protection reason, assigned cohort, rollout timestamp, actual exposure and flags for newly created/redirected/removed pages. |
| Opportunity queue | Evidence ID and date, verified bot class and repeated miss counts, clustered intent, existing coverage, other demand evidence, disposition and owner. Redact raw paths with secrets or personal data. |
| Measurement | Authorized source/export ID, timezone, exact filters and metric definitions, weekly treatment/control sessions and engaged sessions, page denominators, missingness, measurement changes and overlapping reports. Keep named search reports separate. |
| Inference | Raw growth in both cohorts; ratio of growth; primary design and estimates with intervals; pre-trend, placebo dates and empirical tail fraction; sensitivity results and deviations. Include a chart of group volumes and the ratio with marked events. |
| Safety | Google clicks and impressions versus a comparable untreated organic series where available; direct indexation checks for priority pages; conversion guardrails; stop/rollback recommendation tied to criteria and review. |
| Conclusion | Supported change, suggestive change, no clear change or not estimable, with reason; what cannot be attributed; next test or data required. Review an existing page or staged cohort before expanding the bundle. |
