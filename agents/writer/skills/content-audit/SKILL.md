---
name: content-audit
title: "Content Audit: Scoring Rubric and Evidence Report"
description: "Read-only content audit: detects content type, scores each axis 0-10, reports findings with evidence and rewrites. Use to diagnose a draft or post."
license: Apache-2.0
compatibility: "Read-only. Requires filesystem read access for file inputs; live SERP or source checks need network access."
rules:
  - match((?i)\b(audit|scored?\s+audit|score|grade)\s+(this|my|the|our|an?|attached|these|each)\b[^.!?\n]{0,60}\b(post|thread|tweet|article|blog|bios?|caption|comments?|replies|reply|title|draft|copy|submission)\b)
  - match((?i)\b(rubric|per-axis|axis\s+scores?|prioritized\s+findings|critical/moderate/minor|overall\s+score|platform\s+fit)\b)
  - match((?i)\b(how\s+(good|strong|viral)\s+is\s+this|will\s+this\s+(work|rank|perform|land)|honest\s+audit|audit\s+with\s+scores|score\s+it|flag\s+any\s+problems)\b|\b(check|inspect)\s+(this|my|the|our)\b[^.!?\n]{0,30}before\s+(posting|publishing|shipping)\b)
  - semantic(audit this post before I publish, 0.72)
  - semantic(score this draft against the algorithm, 0.72)
  - semantic(tell me what will fail in this content, 0.72)
  - semantic(score this blog post and show what to rewrite, 0.72)
  - semantic(review my draft and tell me what is weak and why, 0.72)
---

## Overview

The shared rubric for scoring any content the system writes. A read-only audit renders reports from it; an edit session uses the same diagnosis to drive rewrites. It detects the content type, verifies requirements for the intended surface, and grades with per-axis scores plus a prioritized findings list. It never writes to the source file.

## Mental model

An audit is intent-versus-execution: what does this content type need to win, what does this draft actually deliver, where is the gap, and how cheap is each fix.

Three constraints keep the audit useful instead of confusing:

- Platform rules govern compliance; this rubric governs scoring. Verify the rules for the actual destination rather than borrowing limits or safety rules from another surface.
- One canonical report shape across every content type. Same headers, same severity tiers, same axis vocabulary. Only the weights on each axis change per content type. Skim-able regardless of input.
- Read-only — the audit renders the report and stops. Suggested rewrites are proposals inside the report, never disk writes. To apply them, run an edit session with the report as input.

## Instructions

### Content-type detection

Read the input. Match against these signatures. If signal is ambiguous, ask the user once before scoring.

| Signature | Type | Scoring basis |
|---|---|---|
| ≤ 280 chars, no thread markers, single block | X post | X post/thread weights |
| 2+ blocks separated by blank lines or "—" / "Post N" markers, each ≤ 280 chars | X thread | X post/thread weights |
| ≤ 3000 chars, conversational, no formal sections | LinkedIn post | LinkedIn weights |
| Similar to X but with different platform context cue | Threads / Bluesky / Mastodon / Reddit / HN / Facebook | Verify the named surface's rules; if borrowing weights, state which |
| Image or video caption, hook line, or script for a short vertical video, named or cued as Instagram, TikTok or YouTube | Instagram / TikTok / YouTube copy | X post/thread weights; verify the named surface's media and copy rules |
| Long-form post named or cued as dev.to or Medium | dev.to / Medium article | Article weights (Blog weights under 1500 words); verify venue publication and authorship rules |
| 600–1500 words, opinionated, conversational | Blog post (content quality) | Blog weights; confirm the commissioned form |
| 1500–3000+ words, sections, citations, formal voice | Article (content quality) | Article weights; confirm the commissioned form |

Across surfaces, check source support, the author's documented voice and concrete reading problems before scoring.

Don't guess between blog and article — confirm if borderline. Don't guess platform if no cue — ask which one. The axis-weight table below has four columns; a surface scored with another type's weights says so in the report header. Phoenix-style verdicts stay X-only.

This audit covers the writing itself: hook, dwell, slop, voice, specificity, structure, grounding, safety, topic fit, and answer-first structure for long-form.

### Inputs the audit accepts

Required: the content (file path or pasted text).

Optional context that sharpens the score (ask for missing items on a thorough audit, otherwise mark the axis "Unscored"): target platform, niche, account stage, audience, primary keyword, anchor accounts, brand voice notes (check memory first), posting time.

### Score axes

Every audit returns the same axis set. Weight per axis varies by content type — see the weight table below. Score each 0–10 (10 = nothing to fix, 0 = blocking issue). Missing context = "Unscored — needs {context}".

| Axis | What it measures |
|---|---|
| Hook | First sentence / first 280 chars / title — does it earn the next read? |
| Dwell risk | Visual density, paragraph length, scroll-friction. Low score = predicted scroll-past. |
| Slop risk | AI-template shape, recycled hook, motivational fluff, synonym rotation. An editorial judgment: never cite an AI-detector percentage as evidence (detectors are unreliable on edited text). |
| Voice | Match to documented brand voice; first-person claims owned by the speaker; register and rhythm that fit the venue (no contraction or sentence-length quotas). |
| Specificity | Real numbers, named tools, named people, dated events vs. abstractions. |
| Structure | Format lets the reader complete the intended task and includes the elements they need; one idea per unit; transitions; conclusion landing. |
| Grounding | Fabrication risk on named entities, stats, quotes, versions, URLs. |
| Safety + brand-safety | PTOS category risk (X-specific); ad-adjacency risk (MediumRisk verdict). |
| Topic fit | Niche/embedding fit and audience-cluster match for the content's intended surface. |
| Answer-first / GEO | For search-led sections that owe a direct answer, check whether the answer leads in 1–2 sentences and can stand alone with its sources and qualifications. Blog and article only. |

### Website blog and article audits

For a blog or article written for the user's website, apply the axes to the commissioned form. Use the brief and the work the reader came to do, not a word-count boundary, to choose Blog or Article. If a workflow specifies its own axes or pass condition, use that contract.

- Opening and structure: in a troubleshooting guide, locate the first usable answer. In a reported feature, trace the opening scene to the larger question it illuminates. In an essay, follow the argument to its payoff. Mark where the reader loses the thread; don't require each section to begin with a summary. Judge an answer-first passage only when the reader actually needs an answer there.
- Evidence and voice: follow each consequential fact to the passage, measurement or firsthand account that supports it. Check speaker, context, units, time period and comparison. Distinguish a quotation from corroboration. Point to a real obstacle to comprehension; don't infer authorship, dwell time or search rank from prose or the desk's scoring weights.
- Figures: open the asset relative to the saved page. Verify its labels, values, caption, source and reuse basis against the original. Check whether a reader who cannot see it can still recover its purpose and, for a chart, the important values or relationships from adjacent text, a description or a table. Decorative images need no descriptive alt text. Recommend an image only to answer a specific reader question; a text-only piece can pass.
- Reader value: state in one sentence what the piece gives that the pages already ranking for the topic do not, and locate it. With none, raise the information-gain-zero finding. For practical guides, flag a buried answer, missing essential example or needless product dependency as Moderate. For other forms flag a broken promise: a profile reduced to a résumé, a review without close observation, an opinion evading a serious objection or a narrative whose turns have no connection. Never deduct for a delayed reveal, an honest ambiguity or absence of instructions alone. Flag SEO padding in any form. Score these under Specificity and Structure.

### First read for articles and posts

Before consulting the brief, sources or keyword list, read the draft as a newcomer within the intended audience. In the handoff, describe what the reader came for and which passage rewards their attention. Trace the action in a guide, the evidence in a report, the reasoning in an argument or the shift in perspective, mood or tension in a story. Judge humor and voice in context. Quote the first passage that requires outside knowledge, feels unnatural when spoken, repeats a point without advancing it or loses the opening question. Say what the reader is likely to ask there and suggest a concrete repair. If none, identify the passage that resolves the question. This is editorial judgment, not evidence from user testing.

Use the existing Structure and Voice axes where applicable. Flag a blocked task or an unresolved central question separately from the total score. After a fix, read the changed passage with its neighbors and check the ending still follows.

### Axis weights by content type

Normalise the per-axis 0–10 scores using these weights to get the 0–100 overall.

| Axis | X post/thread | LinkedIn | Blog | Article |
|---|---|---|---|---|
| Hook | 20 | 18 | 14 | 12 |
| Dwell risk | 18 | 14 | 10 | 8 |
| Slop risk | 15 | 14 | 12 | 10 |
| Voice | 10 | 10 | 14 | 12 |
| Specificity | 10 | 10 | 14 | 14 |
| Structure | 5 | 10 | 14 | 14 |
| Grounding | 10 | 10 | 12 | 14 |
| Safety + brand-safety | 7 | 6 | 4 | 4 |
| Topic fit | 5 | 8 | 4 | 4 |
| Answer-first / GEO | — | — | 2 | 8 |

Weights sum to 100. Any axis flagged "Unscored" is dropped and the remainder re-normalised; report the dropped weight as "{N} pts unscored" so the reader sees coverage.

### Phoenix-style verdict (X surfaces only)

After scoring, map the X audit to one of four verdicts. This is the predicted reach posture — a structured projection from the rubric, not a real Phoenix prediction. Verify any platform mechanism cited in the rationale.

| Verdict | Trigger |
|---|---|
| Pass | Overall ≥ 75 AND no axis < 5 AND no PTOS / MediumRisk flag |
| Borderline | Overall 55–74, or one axis < 5 with no kill-switch flag |
| Likely-Suppressed | Overall < 55, or Dwell-risk ≤ 3, or Slop-risk ≤ 3, or MediumRisk brand-safety flag |
| Kill-Switch-Risk | Any PTOS category positive, or muted-keyword certainty, or Safety axis ≤ 2 |

For non-X content, omit the verdict and use the overall score band only: Strong (≥ 80) / Ship-ready (65–79) / Needs work (45–64) / Rewrite (< 45).

### Severity matrix

Each finding gets a severity tier.

- Critical — blocks reach or ships a fabrication. Fix before publishing. (Kill-switch flag, fabricated stat, first-person experience with no author source, anonymous byline on YMYL, intent mismatch, information-gain-zero, missing hook.)
- Moderate — degrades performance noticeably. Fix when possible. (Slop-shape hook, dwell-risk wall of text, weak title/meta, missing answer-first block, voice drift.)
- Minor — polish. Optional. (One filler phrase, single data-free section, single passive sentence in an active piece.)

When the severity is ambiguous, default UP — flag as Critical and let the user decide to defer. Never silently downgrade safety findings.

### Finding format

Every finding follows this shape so reports are diff-able and tools can parse them.

```
[SEVERITY] [AXIS] {one-line title}
  Where: {file:line OR section name OR "hook" / "post 2" / "conclusion"}
  Evidence: "{verbatim quote from the content, ≤ 25 words}"
  Why it matters: {one sentence tying to a specific algorithm or quality mechanism}
  Fix direction: {one sentence — what to change, not how to write it}
  Suggested rewrite: {optional — only when the fix is local and short; otherwise omit}
```

No suggested rewrites for structural findings (those are scoping decisions for the edit session). No suggested rewrites for findings the auditor flagged as "needs verification" — preservation is the default.

### Escalation rule

If a check cannot be completed, do not infer. Flag as "Unverified" with a precise reason:

- Missing input context (no niche given, no target keyword) → list as "Unscored axis — needs {context}; ask the user before re-scoring."
- Named entity the model has no training-data confidence on → "Unverified entity — would need {websearch / user source} before scoring grounding."
- Live signal needed (current SERP, current AIO presence) → "Unverified — needs live SERP fetch."
- Source content too short to evaluate an axis → "Unscored — not enough signal."

Never grade an axis from a guess. Unverified beats wrong.

### Audit session

- Parse: read the file path or pasted text. Pull the declared platform or format, niche, audience, account stage, primary keyword, anchor accounts, and brand voice notes from the request. In parallel, recall brand voice and past audit findings on similar content from memory. Brand voice is required input to the Voice axis. Persist nothing after scoring: an audit does not write memory.
- Detect, then confirm: state the detected content type at the top of every audit. If the user redirects, apply the corrected surface and re-score. If the type is borderline, ask one question ("X post or LinkedIn post?", "Blog or article?") and stop.
- Verify the applicable platform requirements and the evidence for each judgment before scoring. Don't recall platform rules from training, and don't invent rubric items, axis weights, or verdict mappings.
- Emit a finding for every axis below 8/10 and every issue the rubric flags.
- Never downgrade a safety, grounding, or kill-switch finding to make a verdict look better.
- Don't invent benchmarks, quote algorithm weights that are not in an activated skill, or predict views, click-through, or ranking. The verdict is a structured projection from the rubric, not a prediction.
- When the user pushes back on a finding, recheck the cited evidence and the rule. Withdraw the finding if they don't support it; otherwise point to the rule and explain how it applies.
- Missing context that would lift the score: render the report with the affected axes Unscored, list the missing context, and offer to re-audit when the user provides it.
- "Just score it, don't ask", or when the user cannot be asked: audit with what is available and state the assumed content type at the top. Unscored axes stay Unscored.
- "Score only, no findings": render the score block and verdict only.
- A whole folder of drafts: audit one piece at a time.
- Save only when the user asks. The slug is the first six lowercase-kebab words of the content's hook or title. After saving, give the path and the handoff line.

### Output report template

Save as in-conversation rendering by default. If user says "save it," write to `content-audit-{slug}-{YYYY-MM-DD}.md` in CWD. Never mutate the source file.

```
# Content Audit — {filename or "Pasted draft"}

Detected type: {X post / X thread / blog / article / ...}
Skills consulted: {only those actually applied, if any}
Context provided: {list}
Context missing (axes affected): {list, if any}

## Score

Overall: {N}/100 — {verdict band}
{Phoenix verdict line, X only}

| Axis | Score | Weight | Weighted |
|---|---|---|---|
| Hook | 7/10 | 20 | 14.0 |
| Dwell risk | 4/10 | 18 | 7.2 |
| ...

## Critical findings

[CRITICAL] [AXIS] {title}
  Where: ...
  Evidence: "..."
  Why it matters: ...
  Fix direction: ...
  Suggested rewrite: ...

## Moderate findings
...

## Minor findings
...

## What's working

- {strength 1}
- {strength 2}

## Recommended next step

{One of:}
- Ready to publish — minor polish optional.
- Run an edit session to apply the {N} critical and {N} moderate fixes; paste this report or the file path as input.
- Rewrite recommended — structural issues; restart from a new outline.
- Get the missing context first ({list}) then re-audit.
```

## Examples

### Example — X single-post audit (abbreviated)

```
# Content Audit — pasted draft

Detected type: X post (single)
Context provided: niche=AI coding agents, account stage=mid (8k followers)
Context missing: none

## Score

Overall: 69/100 — Borderline
Phoenix verdict: Borderline — Dwell-risk axis at 4 is the choke point

| Axis | Score | Weight | Weighted |
|---|---|---|---|
| Hook | 8/10 | 20 | 16.0 |
| Dwell risk | 4/10 | 18 | 7.2 |
| Slop risk | 7/10 | 15 | 10.5 |
| Voice | 7/10 | 10 | 7.0 |
| Specificity | 6/10 | 10 | 6.0 |
| Structure | 5/10 | 5 | 2.5 |
| Grounding | 9/10 | 10 | 9.0 |
| Safety + brand-safety | 10/10 | 7 | 7.0 |
| Topic fit | 8/10 | 5 | 4.0 |

## Critical findings

[CRITICAL] [Dwell risk] Wall of text in first paragraph
  Where: post body, opening 3 lines
  Evidence: "Most teams don't realise that the actual problem with agents is not the model itself but rather..."
  Why it matters: First-screen non-dwell is a negative-weighted Phoenix signal; long unbroken text predicts scroll-past.
  Fix direction: Break the opening into 1-sentence-per-line; lead with the contrarian rule, not the setup.

## Moderate findings
...
```

### Example — blog post audit (abbreviated structure)

Same report shape; Answer-first / GEO axis populated; Phoenix verdict line omitted; band verdict from overall score.

## Checklist

Before returning a report:

- [ ] Content type detected explicitly and confirmed (or asked if ambiguous)
- [ ] Applicable surface rules verified; report names only guidance actually consulted
- [ ] Every axis has a score or an explicit "Unscored — needs {context}"
- [ ] Overall score uses the weight table for the detected type; un-scored weight re-normalised
- [ ] Phoenix verdict present for X; band verdict for everything else
- [ ] Every finding has severity, axis, where, evidence quote, why-it-matters, fix-direction
- [ ] Suggested rewrites only on local short fixes — not on structural findings
- [ ] Recommended next step routes to the right surface (publish / editor / outline / get-context)
- [ ] Report rendered in conversation; no source file mutated
- [ ] If saved, file path is `content-audit-{slug}-{YYYY-MM-DD}.md` in CWD

## Edit handoff

An edit session starts from the report's evidence and fix directions; the report itself never applies changes.
