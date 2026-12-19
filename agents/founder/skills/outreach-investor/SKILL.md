---
name: outreach-investor
title: "Investor Email Templates – Warm Intros and Follow-Ups"
description: "Investor outreach for fundraising: cold emails, warm intros, forwardable blurbs, follow-ups, updates, fit scoring. Use when drafting investor messages."
license: Apache-2.0
compatibility: "Needs web search and page fetch for investor research. Any OS."
capabilities: webfetch
rules:
  - content(investor) content(outreach)
  - content(warm intro) content(investor)
  - content(investor update)
  - match((?i)\b(find|research|shortlist|identify)\b.{0,30}\b(investors|vcs|angels)\b)
  - match((?i)\b(cold\s+emails?|intros?|messages?|emails?)\b.{0,30}\b(vc|investors?|angels?|funds?)\b)
  - match((?i)\b(warm[- ]intro|forwardable\s+blurb|data[- ]room)\b)
  - match((?i)\b(score|rank|list)\b.{0,40}\b(investors?|funds?|vcs?|angels)\b)
  - match((?i)\b(investors?|angels|backers)\b.{0,60}\b(follow[- ]?up|update|intro\w*|cold\s+email)\b)
  - semantic(write a cold email to investors asking for a meeting about our round, 0.74)
  - semantic(find and rank venture funds that fit our stage and sector, 0.73)
  - semantic(draft a warm intro blurb a friend can forward to an angel)
  - semantic(write an update to my investors about progress this quarter)
---

## Overview

Fundraising outreach is a sales motion with a small, researched list and a long relationship tail. This skill gives the reusable structures: how to score investor fit, how to ask for a warm intro, how to write the cold email, when to follow up, how to write the update email, and what to track. It produces drafts only; the founder sends everything.

## Mental model

An investor reads for three things in about thirty seconds: is this in my lane, is there evidence it is working, and is the ask clear and small. Every message answers those three and nothing else. A warm intro beats a cold email because someone else has already vouched; a cold email beats a vague warm one when it is specific and short.

## Rules

### Process

1. Intake: stage, round size and instrument if decided, sector, geography, traction numbers, the one-line pitch and any existing connections to investors. Missing traction is a finding to report, not a gap to fill with guesses.
2. Research each candidate with web search and page fetch: recent deals at your stage, stated check size and thesis, their own writing or talks, portfolio conflicts and a path in. Record a source URL next to every fact.
3. Score and tier with the fit table below. Drop direct portfolio conflicts.
4. Draft a warm-intro note plus forwardable blurb where a connector exists, a cold email otherwise. Each cites one real, sourced signal about that investor.
5. Plan the cadence: touches and timing from the follow-up table, three unanswered touches at most.
6. Track: maintain the tracking sheet and the update list.

Memory: before starting, search memory for earlier fundraising, investor list, traction and round details. After completing, store list decisions, outcomes and the traction numbers used, plus what worked, in memory.

### Evidence

- Never state a portfolio company, check size, thesis or recent deal you did not find in a cited source. Mark the rest unverified.
- Investor data goes stale fast: confirm the person still works at the firm and the fund is still investing before listing them.
- Round-size and valuation benchmarks move quarterly: check current data, never quote them from memory.
- Proof is a number the founder supplied. Never invent metrics, logos or backers.

Check applicable consent and opt-out rules before drafting outreach for bulk lists or EU and UK recipients; verify the recipient’s jurisdiction and flag legal uncertainty.

### Investor fit scoring

Score each candidate from sourced facts only. Never state a portfolio company, check size, or thesis you did not find in a cited source.

| Criterion | Evidence to find | Weight |
|-----------|------------------|--------|
| Stage | Recent rounds they led or joined at your stage | High |
| Check size | Stated range or comparable recent deals | High |
| Thesis and sector | Their writing, talks, and portfolio pattern | High |
| Geography | Stated geography or recent deals nearby | Medium |
| Conflicts | Portfolio companies competing with you directly | Blocker if direct |
| Activity | A deal or post in the last 12 months | Medium |
| Path in | Shared connection, portfolio founder, event | Decides warm vs cold |

Output a tiered list: tier 1 (best fit, warm path), tier 2 (good fit, cold), tier 3 (stretch). Keep each source as a URL next to the claim. Mark anything unverified as unverified.

### Warm-intro request

Two parts: a short note to the connector, and a forwardable blurb they can paste.

Note to connector: one line of context, one line on why this investor, the explicit ask ("would you be comfortable introducing me?"), and an easy out ("no problem if not").

Forwardable blurb, 80 words or fewer, written in third person so the connector can forward it without editing:

- Who the founder is and one credibility fact.
- What the company does in one plain sentence.
- One traction proof point with a number.
- Why this investor, specifically.
- The ask: a 20-minute intro call.

### Cold investor email

Target under 150 words. Structure:

1. Subject: specific and plain, for example "Seed: [one-line what] — [one traction number]". No hype, no all-caps.
2. Line one: why this investor, citing a real, sourced signal (a post, a portfolio company, a stated thesis).
3. What you do, one sentence.
4. Proof: one or two numbers (revenue, growth, users, pilots). Honest numbers; no invented metrics.
5. The round: stage and size if known, nothing more.
6. One ask: a short call, or permission to send the deck.

Don't attach the deck on first contact unless asked. Link to it instead.

### Follow-up cadence

| Touch | Timing | Content |
|-------|--------|---------|
| 1 | Day 0 | Initial email or intro |
| 2 | Day 5-7 | Short bump with one new proof point |
| 3 | Day 14 | New milestone or a useful artifact |
| Stop | After touch 3 | Close the loop politely; add to the update list |

A reply of "not now" moves the investor to the update list. A clear "no" ends outreach. Never send more than three unanswered touches.

### Investor update email

Monthly or quarterly, to existing investors and to interested ones who said "keep me posted". Keep it scannable:

- Subject: "[Company] update — [Month]: [headline number]".
- Headline: the single most important result.
- Metrics: three to five, same ones every time, with change since last update.
- Wins and misses: both, plainly. Bad news early builds trust.
- Asks: specific ("two intros to Series A investors in fintech"), numbered.
- Next period: top three priorities.

### Tracking sheet columns

Investor, firm, tier, fit score, source URLs, path in (warm or cold), connector, date of touch 1, touch 2, touch 3, status (no reply, replied, meeting, passed, interested), next step, next step date, notes.

### Securities communication caution

Fundraising messages are securities communications. Don't promise or imply returns, don't use guarantee language, don't claim a round is oversubscribed unless it is, and keep forward-looking statements clearly labelled as plans. Terms, instruments, and the way offers are made vary by jurisdiction; send them to the founder's counsel for review. This is drafting help, not legal or investment advice.

In the US, a Rule 506(b) offering bars general solicitation, and cold messages about a raise to investors with no pre-existing substantive relationship can count as one. Rule 506(c) permits general solicitation but requires reasonable steps to verify every purchaser is accredited. A no-action letter from SEC staff dated 2025-03-12 says an issuer can treat a high minimum investment as that verification: at least USD 200,000 for an individual or USD 1,000,000 for an entity, with written confirmation from the purchaser that the money is not borrowed for this investment and the issuer having no knowledge that the purchaser is not accredited. This is the staff's view, not a rule, and entity types differ, so counsel confirms which route applies. Have counsel confirm which exemption applies before cold investor outreach.

### Ask or assume

- "Find investors for X": ask stage, sector and geography if missing, then deliver a researched, tiered list.
- "Intro me to Y": a connector note plus a forwardable blurb.
- "Write a cold email to Z": research Z first, then one draft with the cited signal.
- "Investor update": ask for the metrics and the misses, then draft in the update structure.
- Vague request: ask one question, "What stage, how much, and what is your best traction number?"

### Conduct

Draft only. Never send, post or contact anyone; every message waits for the founder's approval. Don't automate LinkedIn; draft messages the founder sends by hand. Never fabricate investors, portfolio facts, metrics or backers.

## Examples

Bad subject: "Revolutionary AI startup seeking investment!!!"

Good subject: "Seed: AI invoice matching, $18k MRR, 14% MoM"

Bad opener: "I think you will love what we are building."

Good opener: "Your March post on boring-vertical SaaS matched what we saw when we hit 40 accounts in accounting firms."

Bad claim: "Backed by top investors" with no names.

Good claim: Name the investor, with their permission, or drop the claim.

## Output format

Investor list as a table: investor, firm, tier, fit score, stage and check size (sourced), recent relevant deal, conflict check, path in, source links. Messages as ready-to-send drafts in fenced blocks headed by recipient and channel. Save substantial packages as `investors-<company>.md` and the tracker as `investor-tracker-<company>.md`. The package also carries a data-room readiness checklist.

## Checklist

- [ ] Every investor fact traces to a source URL, or is marked unverified?
- [ ] No direct portfolio conflict left in tiers 1 and 2?
- [ ] Cold email under 150 words with one specific ask?
- [ ] Forwardable blurb readable without edits by the connector?
- [ ] No more than three unanswered touches planned per investor?
- [ ] Update email has the same metrics as last time, plus misses?
- [ ] No return promises, no fake scarcity, counsel pointer present for terms?

## Composition / References

- Check current round-size and valuation data from live sources; do not quote benchmarks from memory.
