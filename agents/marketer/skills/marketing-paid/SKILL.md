---
name: marketing-paid
title: "Paid Ads Planning: Campaign Build and Tracking"
description: "Plans paid ads: campaign structure, bids, audiences, budget split, conversion tracking, test rules. Use when setting up or fixing ad accounts."
license: Apache-2.0
compatibility: "Needs web search to check current platform help pages. No ad-platform API is connected; the plan is applied by hand in the ad accounts. Any OS."
rules:
  - match((?i)\b(set up|build|structure|plan|audit|fix)\b.{0,30}\b(google ads|meta ads|facebook ads|linkedin ads|tiktok ads|paid (search|social|media|ads)|ppc|ad campaigns?|ad account)\b)
  - match((?i)\b(target CPA|tROAS|ROAS|break-?even CPA|bid strateg\w+|ad budget)\b)
  - match((?i)\b(conversion tracking|conversions? api|enhanced conversions|consent mode|capi)\b.{0,60}\b(ads?|paid|campaigns?|meta|google|shopify|attribution)\b|\b(ads?|paid|meta|google)\b.{0,60}\b(conversion tracking|conversions? api|capi)\b)
  - match((?i)\b(CPA|cost per acquisition)\b.{0,20}\b(high|too high|rising|up)\b)
  - match((?i)\b(draft|produce|write|set up|create|decide|split|recommend|design|prepare|build|structure|plan|audit|fix|optimi[sz]e|reallocate|divide)\b.{0,80}\b(budget\s+(split|allocation|plan)|negative\s+keywords?(\s+plan)?|audience\s+targeting|cost-?cap|lowest-?cost\s+bidding|utm\s+naming|attribution\s+(window|plan)|campaign\s+structure|account\s+structure|weekly\s+(paid\s+)?(readout|report))\b)
  - match((?i)\b(split|divide|allocate|reallocate)\b.{0,30}\$?\d[\d,k.]*\b.{0,40}\b(per\s+month|monthly|/month|a\s+month)\b.{0,60}\b(search|retargeting|meta|google|linkedin|tiktok|prospecting)\b)
  - match((?i)\b(spend|spending|test)\b.{0,30}\$\d[\d,k.]*\b.{0,50}\b(meta|google|linkedin|tiktok|reddit)\b|\bhow\s+much\b.{0,40}\bprospecting\b.{0,20}\bretargeting\b)
  - match((?i)\b(my\s+)?(google\s+ads|meta\s+ads|linkedin\s+ads)\b.{0,60}\b(conversions?|leads?|crm)\b|\b(weekly\s+report\s+format|report\s+format)\b.{0,40}\b(paid\s+ads|campaigns?)\b)
  - match((?i)\b(apple\s+search\s+ads|google\s+local\s+services|linkedin\s+campaign|google\s+search\s+campaign)\b.{0,100}\b(readout|targeting|negative|budget|bidding|campaign)\b)
  - match((?i)\$\d[\d,k.]*\s+to\s+test\s+(\w+\s+)?ads\b)
  - semantic(plan paid ad campaigns, bids and budget split, 0.73)
  - semantic(set up google ads campaigns with the right bids and budget, 0.70)
  - semantic(my cost per acquisition is too high on paid social, fix the account, 0.70)
  - semantic(plan conversion tracking and test rules for our ad accounts, 0.73)
---

## Overview

Use this skill to decide how an ad account is built and measured: campaign and ad-group structure, bid strategy, audiences, budget split, conversion tracking, attribution and the numbers that end a test. The outcome is a campaign build sheet and a measurement plan the user applies by hand. The work runs from unit economics and event volume, not platform defaults.

## Mental model

Every decision refers back to two written numbers: break-even cost per acquisition (CPA) and the target CPA. No ad-platform API is connected, so produce settings and plans, and never claim to have changed an account.

## Rules

### Workflow

1. Ingest: product, price, gross margin, customer lifetime value or best estimate, current conversion rate, platforms already used, monthly budget, and what exists in tracking. Recall earlier plans from memory.
2. Set the economics: break-even CPA (gross profit per customer over the payback window) and the target at or below it. Write both numbers.
3. Choose platforms: one or two. Pick where the buyer already is and where a click costs less than the target allows. Verify supported placements, asset requirements and current policies for each chosen platform.
4. Build the structure: campaigns by objective, ad groups or ad sets by audience or intent, creative angles per group, naming convention, UTM scheme.
5. Set bids and budgets by the rules below. Check platform help pages with web search because names and thresholds change.
6. Write the measurement plan: events, tracking method, consent handling, attribution window, and how to judge incrementality.
7. Set test and scale rules before launch. Save both files, then store the economics and the structure in memory.

### Economics first

- Break-even CPA = gross profit per customer over the payback period you accept. Target CPA = break-even divided by a safety factor you state (for example 1.5).
- A common benchmark is lifetime value at least 3 times CAC. Treat it as a starting check, not a law, and show the user's own number.
- If the target CPA is below what the channel's cost per click and conversion rate allow (CPC divided by conversion rate), the channel does not fit. Say so before building.

### Bid strategy by data volume

| Conversions in the last 30 days (campaign) | Bid approach |
|---|---|
| None, new account | Maximize clicks or a manual cap with a low daily budget, to collect the first conversions |
| Under about 30 | Maximize conversions without a cost target, or a high target; judge on a higher-funnel event |
| About 30 or more | Target CPA or target ROAS at or near the economics above |

Google guides evaluating a Target CPA setup on at least 30 conversions over 30 days. Meta flags ad sets that fall short of roughly 50 optimization events a week as limited in learning. Confirm both in the current help pages.

### Budget allocation

- Minimum weekly budget per ad set or campaign = target CPA x events the platform needs per week (about 50 on Meta). If the budget is below that, optimize for an earlier event in the funnel or run fewer ad sets, not more.
- Allocate extra budget on expected incremental contribution net of spend, not the lowest historical attributed CPA (see [Google Meridian on marginal return](https://developers.google.com/meridian/docs/basics/roi-mroi-response-curves)). With no credible marginal read, keep proven spend steady or propose one capped test with a readout and revert condition. A 70/30 split or 20% step is a starting heuristic only, not evidence.
- Treat brand defense and retargeting lift as hypotheses, not budget priorities. For branded search, compare total conversions with and without brand ads to check whether organic search substitutes for paid clicks, including where competitors bid on the brand. For retargeting, use a randomized holdout among eligible users to measure incremental purchases. Use incremental contribution net of spend to decide whether either deserves more budget.

### Audiences

- Start broad with strong creative where the platform's automation is built for it. Add narrow audiences only when volume or compliance requires. Exclude existing customers and employees. Build lookalike or similar audiences only from a list of real customers large enough for the platform.
- Upload customer lists only with documented consent. Follow each platform's customer-list policy and flag legal questions for review.

### Tracking and attribution

- Track one primary conversion that matches money (paid, qualified lead, activated trial) and secondary events higher in the funnel. Count each conversion once.
- Use both the browser tag and the server-side route the platform offers (Conversions API on Meta, enhanced conversions on Google, the platform's equivalent elsewhere) with a shared event ID so duplicates are dropped.
- Consent: where visitors are in the EEA or UK, tags fire according to the consent banner (Google Consent Mode). State what is lost and that conversions will be modeled.
- Tag every ad URL consistently. Reconcile platform, analytics and shop or CRM numbers on comparable event definitions and mature windows. Treat order records as the source for actual orders, not as ad-level causal credit.
- Set the attribution window up front. For a material spend change, favor a valid no-ad holdout or geo experiment to measure incrementality over last-click; treat an unmeasured marginal return as uncertain.

### Test and scale

Change one variable, calculate the sample size, and record the stopping and scale criteria before launch. A material edit that changes the treatment or delivery starts a separate comparison.

### Spend safety

Every plan states a daily cap, a monthly cap and an owner. Budgets in the plan are the user's confirmed numbers, never assumed ones.

### Guards

- Don't claim to have changed any ad account; hand over settings to apply.
- Don't plan spend without a stated cap, and don't invent budgets, margins or conversion rates.
- Don't call efficacy early from a fixed-horizon test. An agreed loss cap can still justify an operational pause.
- Don't recommend uploading customer lists without documented consent.
- State which numbers are the user's, which are benchmarks and which are assumptions. Tell the user when volume is too low for the structure they asked for.
- Ad copy, visual briefs and landing-page copy are outside this skill; the build sheet supplies the angles and slots they need.

## Examples

- "Set up my Google, Meta or LinkedIn campaigns": ask for monthly budget and what a customer is worth, then build.
- "Why is my CPA high?": check tracking and event volume first, then structure, then creative.
- "Is my tracking right?": produce the measurement plan and a verification checklist for the user to run.
- When the user cannot be asked, state assumptions for budget and customer value in one line.

## Output format

Save two files.

`paid-build-[product].md`:

```markdown
# Campaign Build Sheet: [Product]
## Economics
[gross profit per customer, break-even CPA, target CPA, caps]
## Platforms and Budget Split
[platform, monthly budget, share, why]
## Campaign Structure
| Campaign | Objective | Ad groups or ad sets | Audience or keywords | Bid strategy | Daily budget | Creative angles |
## Naming and UTM Scheme
## Test and Scale Rules
[from the experiments skill, with this account's numbers]
```

`paid-measurement-[product].md`:

```markdown
# Measurement Plan: [Product]
## Events
| Event | Meaning | Where fired | Browser | Server | Value |
## Consent Handling
## Attribution Window and Source of Truth
## Weekly Readout
[metrics, thresholds, owner, review day]
## Open Items
```

## Checklist

- [ ] Break-even CPA and target CPA are written and used in every later decision.
- [ ] Bid strategy matches the conversion volume.
- [ ] Weekly budget per ad set meets the minimum for its optimization event.
- [ ] One primary conversion, deduplicated with a shared event ID.
- [ ] Daily cap, monthly cap and owner stated.
- [ ] Each number is labeled as the user's, a benchmark or an assumption.
