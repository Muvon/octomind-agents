---
name: content-formats
title: "Blog Post Formats: Choosing by Search Intent"
description: "Blog post formats by search intent: how-to, listicle, comparison, review, guide, case study. Use when planning or drafting a post meant to rank."
license: Apache-2.0
compatibility: "Web search and page fetch for competitor and source pages; Google-only results features need a user screenshot, Search Console data, or a SERP-data tool."
rules:
  - match((?i)\b(write|draft|plan|outline|refresh|update)\s+(a|an|the|my|this)\s+(long[-\s]form\s+)?(article|blog\s+post)\b)
  - content(listicle)
  - content(glossary)
  - content(pillar)
  - match((?i)\b(write|draft|outline|plan)\b[^.!?\n]{0,30}\btutorial\b)
  - match((?i)\b(search|user|query)\s+intent\b)
  - match((?i)\b(which|what|right|best)\s+(content\s+|article\s+|post\s+)?format\b)
  - match((?i)\bhow[-\s]to\s+(guide|article|post|tutorial)\b)
  - match((?i)\b(vs\.?|versus)\b) match((?i)\b(post|article|blog|review|comparison)\b)
  - match((?i)\b(best|top)\s+\d+\b) match((?i)\b(write|draft|outline|plan)\b)
  - match((?i)\b(comparison|case\s+study|data\s+study|original\s+research|product\s+review|buying\s+guide)\b)
  - semantic(which format should this article use)
  - semantic(write a comparison of two products)
  - semantic(refresh an outdated article so it ranks again)
  - semantic(write a how-to guide for this task)
---

## Overview

Choose an article format that lets the reader finish a task. Search results are one source of evidence about intent; a dominant format is not a ranking requirement. Use this skill for search-led planning, drafting and refreshes, not to impose a search-led opening on every article.

For a short website post, choose one useful answer, example or update and include the evidence and qualification it needs. For a long article, organize several related decisions, comparisons or steps with headings, methods and exceptions. Length follows the reader's task; a brief post need not carry the full guide template.

## Mental model

Ask: what does the reader need to do, what evidence supports that reading, and what can this author add? The ONS user-needs guide starts with an evidenced need, not an assumed solution. Google's people-first questions ask whether a page provides original information, analysis or experience and leaves the reader satisfied.

## Rules

### Read the results before proposing a shape

- Following Ahrefs' intent analysis, inspect content type, format and angle on a sample of actual results. Note the query, surface, locale and date. Are people learning, comparing, choosing, doing, navigating to a site or looking for a place? Treat this as a working interpretation, not Google's official taxonomy. When results are mixed, describe both plausible tasks; weigh reader research or the brief before choosing.
- House evidence rule: a general web search is not a capture of a particular Google results page. Name features such as AI Overviews, shopping or People Also Ask only if the observed result or a source that explicitly measures that feature supports it. A forum result is a lead to investigate, not proof that all readers want an anecdote.
- State what this page contributes: a tested procedure, a decision criterion, primary data, a worked example or a better explanation. Check dates when the decision depends on current versions, prices or events. If there is no useful contribution, report the gap rather than padding to match competitors.

### Format by intent

The shapes below are editorial templates, not engine rules. The source column grounds the underlying task or evidence standard; the suggested layout, sequence and choice of examples are house defaults. Omit a component that doesn't help the reader; do not omit a material condition, limitation or disclosure.

| Reader task | Suggested format and useful elements | Basis |
|---|---|---|
| Complete a task / learn by doing | How-to: prerequisites, ordered actions, success checks, tested versions and actual failure modes. Tutorial: a guided exercise with an achievable learning outcome. Do not imply you ran steps you got from docs. | Diátaxis: four documentation needs; Google: writing procedures |
| Choose from “best” options | List: state selection criteria and exclusions; give each pick's fit, drawback, evidence and current cost if relevant. Explain recommendations; don't score your own product first by default. | Google: high-quality reviews |
| Compare X and Y / switch from X | Comparison: give a conditional verdict and comparable facts in a table. Alternatives: include X's strengths and when not to switch. Attribute specs separately from measurements; state relevant affiliations. | Google: review comparisons; FTC Endorsement Guides, material connections |
| Assess one product | Review: identify the author's experience, comparisons, decision factors, evidence, benefits, drawbacks and who should skip it. Without hands-on evidence, offer a sourced overview rather than a purported hands-on review. | Google: high-quality reviews |
| Understand a field, term, or recurring question | Guide: map the sub-questions and link to deeper work. Glossary: definition, example and useful distinction. FAQ: answer actual questions evidenced by search, support or interviews. Don't manufacture keyword variants. | ONS: user needs; Diátaxis: reference vs explanation |
| Evaluate statistics or a benchmark | Data study: identify sample, dates, method, units, denominator and limitations; give a text/table equivalent for charts. Offer shareable underlying data where appropriate, not identifiable private records. | ASA: integrity of data and methods; AAPOR: survey transparency |
| Learn from a real project | Case study: starting point, intervention, observed result and timeframe, constraints, what failed or transferred. Get permission for private customer material. Don't imply an exceptional outcome is typical. | UK planning team's case-study research; for US ads, FTC Endorsement Guides |
| Reuse a template, checklist or calculation | Provide a usable artifact, worked example and adaptation notes. For estimates, show the formula, inputs, assumptions, sources and limits; obtain fitting review for consequential advice. | ONS: design for the user need; ASA: methods and limitations |
| Understand a change / assess a disputed idea | News: identify what changed, when, who confirmed it and what remains unknown. Analysis/opinion: identify the author's thesis and stake, evidence, and strongest material counterargument; distinguish reporting from opinion. | Reuters: sourcing, attribution, opinion and analysis |

### Firsthand evidence and methodology

Google's review guidance recommends evidence of actual experience and measured comparisons; its Who, How and Why guidance recommends clear authorship where expected and describing AI or automation where readers would reasonably ask how something was made. The FTC Endorsement Guides distinguish the endorser's actual experience from claims made on their behalf.

House intake: ask once for who did what, dates, versions/settings, test logs or photos, criteria, failures, funding/free products and exclusions that matter. State the actual method, not a fictional test protocol. Identify relevant authors or reviewers accurately; for financial or health decisions seek appropriately qualified review. Without the record, change the format to reported synthesis, interview or labelled opinion. Mark gaps only in internal drafts; never invent identities or ship placeholders.

### Editorial visuals

Choose the visual at the passage it clarifies; no visual quota or default hero. These production choices are house practice; the sources below govern the relevant evidence, rights and accessibility checks.

- Recognition: use a real screenshot or photo for the control or physical detail. Check the crop for private data, verify the rights basis and apply required credit. A search result is not a reuse licence (US Copyright Office: using others' work). Original field evidence is not interchangeable with a generated illustration; label schematics or generated artwork accurately (Reuters: attribution and reflecting reality).
- Change over time: plot the verified series with units, dates and a nearby source (ONS: line charts, chart text). For two exact prices, use a small table if clearer. For a process, consider a labelled schematic of the documented steps.
- Accessibility (W3C WAI Images Tutorial): choose the text alternative by image purpose; decorative images get empty alt text. Give a complex chart both a short identification and an adjacent or linked equivalent of the important values, scales and relationships.
- Integration contract: use the site's asset folder and embedding convention; open the resolved image and check labels at narrow reading width. If rights, data or rendering are unresolved, use a text explanation/table or hand off a separate shot note. No guessed URLs or placeholder images.

### Depth, metadata and refreshes

- Cover the evidenced task. Google's self-assessment rejects a preferred word count and changing dates to seem fresh. Don't pad a definition or cut necessary evidence to meet an SEO length.
- Write a specific, accurate title and clear main heading. Google may truncate displayed title links to device width. Write a unique page summary; snippets usually come from page content and can vary by query.
- In a search-led introduction, put the result or qualified answer early; use headings meaningful on their own (NN/g: scanning). This is not a lead formula for news or narrative. Link to verified destinations with descriptive anchors; an unknown URL belongs in a handoff note, not the published page.
- Keep visible dates and corresponding structured values consistent (Google: byline dates). Investigate stale facts, changed intent or traffic changes; a click decline alone doesn't diagnose stale copy. Prefer meaningful revision when the page remains useful (Google: core updates). House handoff: retain the URL and purpose where appropriate, recheck dated facts, and list substantive changes.

## Examples

“Notion vs Obsidian for research notes”: compare actual offline use, sync, export, and price at a stated date. Say who should choose which. Use “in our trial” only when the author supplied a trial; otherwise attribute each capability to its documentation.

“What is a canary deployment?”: give the definition and one illustrative rollout. Call it the team's rollout only if the team supplied the percentages and rollback trigger.

## Checklist

- [ ] Reader task, evidence, format and original contribution are explicit; unobserved result features aren't reported.
- [ ] Experience, test methods, claims, byline and disclosures match the available records.
- [ ] The title promises what the page delivers; dates reflect real changes; links resolve.
- [ ] Each visual has a purpose, cleared source, working embed and appropriate text alternative.
- [ ] Unresolved evidence or assets stay outside the publishable draft.

## Composition / References

Verify material claims separately, and do not treat citation eligibility as observed visibility. Format and visual decisions are grounded above at their point of use; checklist items summarize those decisions, not additional ranking signals.
