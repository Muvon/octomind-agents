---
name: video-hooks
title: "Video Hooks: TikTok, Reels, Shorts Retention Guide"
description: "Video hook playbook for TikTok, Reels and Shorts: opening patterns, loops, re-hooks, retention review. Use when drafting a script or fixing early drop-off."
license: Apache-2.0
compatibility: "Stack-agnostic."
rules:
  - content(short-form video)
  - content(video hook)
  - content(video ad)
  - match(\bvideo\s+hook\b)
  - match(\b(first|opening)\s+\d+\s*(seconds|s)\s+of\s+(the\s+)?(video|clip|reel|short|ad)\b)
  - match(\bopens?\s+with\b.*\b(video|clip|reel|short|ad|shot|frame)\b)
  - match((?i)\b(go(ing|es)?|went)\s+viral\b) match((?i)\b(video|clip|reel|shorts?|tiktok)\b)
  - match((?i)\b(retention|skip)\s+(rate|graph|chart|curve|drop)\b) match((?i)\b(video|clip|reel|shorts?|tiktok|viewers?)\b)
  - match((?i)\b(trial\s+reels?|swiped\s+away|viewed\s+vs\.?\s+swiped)\b)
  - semantic(make the opening of this video stronger)
  - semantic(the first few seconds of my reel are too weak)
  - semantic(write a hook for this short-form video)
  - semantic(how do I get viewers to keep watching past the first second)
  - semantic(my retention drops in the first 3 seconds, what should the opener be)
  - semantic(how do I make this tiktok go viral)
  - semantic(viewers drop off in the middle of my short, how do I fix it)
  - semantic(how should this reel end so people rewatch it)
  - semantic(my short flopped, read the retention chart and tell me what to re-cut)
  - semantic(test different hooks for this reel before posting to followers)
---

## Overview

Draft an opening someone can understand from the first shot, then test it against the account's own results. A product ad, a tutorial and a returning-follower series need not start alike. No opener, timestamp or retention percentage guarantees reach.

## Mental model

Write what the viewer sees and hears, what question that raises and where the edit answers it. Separate three kinds of evidence: an ad platform's creative advice, the channel's observed analytics and the editorial hypothesis you want to test.

## Rules

### Choose a promise you can keep

- For a TikTok performance ad, introduce the proposition in the first three seconds; use the opening shot, sound and on-screen copy to make it clear. TikTok Ads Manager’s “Creative best practices for performance ads” recommends this for advertisers, not as a universal cutoff for organic video. For a YouTube ad, Google Ads’ ABCDs of effective video ads recommend attracting attention, branding early, connecting and directing the viewer. Show the product solving the problem if that tells the story better than a logo card.
- Before publishing a number, testimonial, comparison or implied product result, match it to its evidence. For US advertising the FTC Policy Statement Regarding Advertising Substantiation requires a reasonable basis for objective express and implied claims before dissemination. Don't turn an anecdote into a typical result.
- Caption speech and meaningful sounds, synchronized with the action, for viewers who cannot hear them (W3C WAI, “Captions/Subtitles”). Hook text alone is not a caption for the rest of the clip. Preview the opening muted and with sound; these are two review conditions, not claims about audience sound settings.

### Sketch distinct openings, not eleven near-identical lines

These are editorial options. Select by what the brief actually supplies; the examples are not rankings or performance predictions.

| Evidence in the brief | Opening to try | What the next shot must supply |
|---|---|---|
| An observable result | Start mid-demo or show the finished object | Repeatable steps or a before/after with the same conditions |
| A familiar failure | Name the problem or address a specific viewer | The actual failure and a fix |
| A misconception with a counterexample | Contrast expectation with outcome | Evidence that warrants the correction |
| A real test or surprising number | State the question or a sourced finding | Sample, context and result; no invented percentages |
| Multiple useful steps | Promise a list, or ask a question | Deliver the promised items or answer |
| A relevant firsthand story | Start with the turning point | Identify whose experience it was; don't script a fake confession |

For each candidate, write the first frame, line or meaningful sound, and text, then the payoff. Try a cut, close-up, motion, still frame or text reveal where it clarifies the change. If a greeting or preamble only delays the promised information, cut it. For a share-oriented brief, say whom it helps and why, not how many sends a platform supposedly rewards.

The local `short-video` workflow (`script/write` and `script/judge`) requires five variants of the first two seconds, one with the payoff or tension apparent in that window. It checks source tracing, original commentary, no inducement for engagement, and a last line that lands the payoff. Those are production acceptance checks, not platform policy. Outside that workflow follow the brief's variant count and duration. For reused footage name its source, permission and what the edit adds; the reused-content section of YouTube's channel monetization policies concerns monetization, separate from copyright clearance.

### Edit the middle and the ending

House editing test: after each answered question, mark what the viewer still needs. Cut a redundant beat or introduce the next demonstration; don't add a cut merely to hit a clock interval. End on the result, a necessary caveat or the requested action. Test a matched end/start frame only if it preserves the payoff on a single viewing.

### Diagnose and compare

- Use the metric the platform actually reports. On Shorts, “Stayed to watch” in YouTube Studio's content analytics compares viewing with swiping away; dips in YouTube Help’s “Measure key moments for audience retention” mark skipping or leaving, not the reason. A spike can include rewatching; it does not establish that viewers liked that moment.
- Log the first material drop, the corresponding frame or line, and one plausible explanation. Recut one variable to test that explanation; compare like placements, lengths, audience and reporting windows. If multiple things change, report a concept comparison, not a causal result. If a dashboard lacks a measure, say so rather than guessing a hook or hold rate.
- For Instagram, Meta's Trial Reels (see “Test Content With Non-Followers Using Trial Reels”) show trials to non-followers first. Check insights after about 24 hours; optional auto-sharing uses views in the first 72 hours. This is not randomized assignment. For paid TikTok creative exploration use visibly distinct concepts as the ad guide recommends; for testing one hook, hold the rest of the cut steady.

## Examples

- "Today I'll show you how our tool works" → show the migration failing on the test database. Ask "Which column is missing?" and answer on the next shot. The screen recording is the evidence.
- A dip coincides with an on-screen table. "Tables lose viewers" → "At 0:08 the labels become too small on my phone; test a close-up against the original." Record the result, not a universal rule.

## Checklist

- [ ] Each variant specifies an opening shot and line, the intended viewer and a payoff supported by the source.
- [ ] The promise survives muted viewing; essential audio has captions. Rights and objective ad claims have been checked.
- [ ] Middle and ending deliver the promise without filler. The requested variant count and review contract are met.
- [ ] Any performance conclusion names its metric, audience, comparison and limits; untested changes are proposals.
