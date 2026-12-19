---
name: content-article
title: "Long-Form Content Writing: Research, Citations, SEO"
description: "Research, outline and draft a sourced article, feature, comparison or guide. Use for long-form briefs where readers need evidence, context and limits."
license: Apache-2.0
compatibility: "Needs web search and page fetch for research. Saves Markdown to the working directory; Word or PDF export needs the document tools."
capabilities: shell documents webfetch variety
rules:
  - match((?i)\b(write|draft|create|produce|research|deliver)\s+(?:(?:me|us)\s+)?(?:(?:an?|one|the|our|\d+|two|three|four|five|six|seven|ten|several|some|a\s+few|long[- ]form|long|short|finished|proper|full|thorough|researched|detailed|comprehensive|in[- ]depth|complete|definitive|seo|pillar|how[- ]to|beginner'?s|ultimate|practical|step-by-step|well-sourced|cited|source-backed|standalone|concise|cohesive|useful|helpful|evergreen|original|unique|new|english|blog|website|reader-first|best[- ]fit|\d[\d,]*[- ]word|(?:series|set|batch|cluster)\s+of)[, ]+(?:and\s+)?){1,10}(articles?|guides?|explainers?)\b)
  - match((?i)\b(well-sourced|citation-backed|source-backed|researched|authoritative|cited)\b[^.!?\n]{0,30}\b(guide|article|explainer)\b)
  - match((?i)\b(guide|article|explainer)\b[^.!?\n]{0,80}\b(inline\s+(citations|links)|rank\s+for|grounding\s+report|SEO[- ]structure)\b)
  - match((?i)\b(1500|2000|2500|3000)[-\s]?(word)?\s*(article|guide|piece|explainer)\b)
  - match((?i)\brefresh\s+(an?|the|my|this|our)\s+(old\s+|outdated\s+|existing\s+)?(article|guide)\b)
  - match((?i)\b(write|draft|create|produce|research|turn\b[^.!?\n]{0,60}?\binto)\s+(?:(?:me|a|an|the|our|my)\s+){0,2}(?:(?:long[- ]form|researched|reported|in[- ]depth)\s+blog\s+post|linkedin\s+(?:article|newsletter\s+issue))\b)
  - semantic(write a researched article with citations on this topic, 0.76)
  - semantic(build a pillar page for this topic cluster, 0.76)
  - semantic(research and draft a long guide with sources and an outline, 0.76)
  - semantic(write a thorough SEO article of about two thousand words, 0.76)
---

## Overview

Write a researched guide, feature, comparison or explainer for a website. Deliver Markdown and an editor's record of what was verified. Choose by the reader's task and destination, not a word-count boundary. A short website opinion post develops one defensible take; a promotional thread is a separate social draft. If the job is to shape supplied material rather than report a new piece, start with a source-led brief or outline.

## Mental model

Decide what the reader needs to understand, what this reporting adds, and which source could disprove the central claim. Google’s people-first guidance asks about originality, evidence and whether the reader leaves satisfied; it does not prescribe a length or structure.

## Rules

### Choose what makes this piece worth reading

- Ask what the audience brings and what might surprise, move, entertain or enlighten them. A reader may want a new way to hear a song, a fair account of a dispute or the pleasure of a well-told story. None needs a checklist.
- In a tutorial, start where the reader starts, name required access before the first action, show what success looks like and how to recover. In an explainer, let the reader apply the distinction to a second case. In a feature, follow the tension as far as the reporting allows. In criticism, connect an interpretation to a specific choice in the work. In an argument, meet the strongest fair objection. Repair a skipped inference instead of adding a summary.

Settle these before the outline. Search placement is worked on afterwards and never replaces them.

- Name the contribution in one sentence: what this piece holds that the pages already ranking for the question do not, such as original reporting, a revealing comparison, a close reading, a tested procedure or a new synthesis. Google's people-first questions ask whether a page adds substantial value beyond the other results and whether a reader would bookmark it or send it to a friend; its guidance on AI features treats a restatement of available information and lists of common knowledge as low value. With no contribution, change the angle or recommend not publishing.
- Answer direct questions early. News leads with the development; a profile can begin with an observed gesture. Give readers a reason to stay without spoiling a narrative turn.
- Choose details that do real work. A restaurant review might trace how one dish changes across courses; a refund guide might show a claim from receipt to repayment. Label hypotheticals and never pass them off as reporting.
- Tell the reader something they did not know, or take a position a reasonable reader could dispute and defend it (Paul Graham, "How to Write Usefully"). Delete a paragraph any competitor could publish unchanged, an FAQ that restates the body, and a heading written for a keyword rather than a question.
- Ask what stays with the reader: a useful answer, a striking image, a changed judgment or an unresolved question they can now name. Sharing is not a requirement.
- Write sentences you would say aloud to this reader and cut promotional wording; Nielsen Norman Group measured concise, scannable, objective text as far more usable than promotional text. A product appears where it does part of the job, after the reader can already do the job without it.
- State a limit once, where it changes the reader's decision. Method notes, check dates and remarks such as "untested here" or "we found no study" belong in the grounding report, not through the body. Don't write as a "we" with habits nobody supplied ("the example we point teams to"); give the recommendation directly.
- Cut accidental repetition and padding. Keep a refrain, pause or digression when it changes pace, meaning or emotional weight.
- A keyword pass on the finished draft may change the title, headings and links. It does not move the payoff down, add sections that repeat the body or lengthen the piece.

### Report before choosing the shape

- AP’s News Values and Principles calls for accurate quotations and undistorted visuals. Verify text and images against the record. Read the underlying document, dataset or interview, not the search snippet. Check dates, units, denominators, quoted words and the limits of the source. A vendor manual can establish a setting; it cannot independently establish that a product is best. Follow up contested claims independently, narrow them, or leave them out. Familiarity is not verification.
- Apply Google’s review guidance and its “Who, How, and Why” questions: tell readers who did the work and how where relevant. Use “we tested” only for a test the author documented. Give the conditions, drawbacks and evidence behind a recommendation. Without a test, compare the published specifications and say so once, next to the recommendation. Never invent a byline, interview, scene, quote or result. Explain AI assistance when readers would reasonably ask how the work was made.
- Refreshes: recheck dated facts and note substantive changes. Do not change dates solely to make old content look fresh.

### Choose a form the evidence can carry

- A practical question can start with its answer. A reported feature can start close on an observed detail, then widen to explain why it matters to someone outside the scene. Don't manufacture a scene to borrow the effect. Compare like with like in a decision guide; let the timeline carry a piece when the order of events explains the outcome.
- Edit for the reader's task. Use the reader’s terms and headings that name the question. Cut background that doesn’t help answer it. Preserve terms that matter, including the author's own vocabulary. House editing test: read the transitions without the headings; if the reasoning jumps, add the missing link rather than a stock phrase. No mandatory paragraph length, opening rhythm or ending.
- If discovery through search matters, write a concise, descriptive title and an accurate page-specific description: Google’s guidance on title links and snippets sets no fixed character limits. For a hub, link to the deeper page where a reader needs it; use descriptive anchors and real destinations rather than requiring a link in the first 100 words.

### Make figures part of the reporting

Use a documented screen or photograph when recognition matters, a sourced chart for a pattern, a schematic for a mechanism, or no figure when prose is clearer. An original photo can substantiate experience; a stock image cannot. Label illustrations so they cannot be confused with observed evidence.

For images you didn't make, check the actual reuse terms; for example CC BY 4.0 requires credit, the licence link and an indication of changes. Describe the relevant detail of an informative image in its alt text; give a purely decorative image empty alt text. For a complex chart, put the source below it and give the reader equivalent data or a description of the important scales, relationships and values. Follow the site's asset conventions, check the final embed and keep requests for missing shots out of publishable copy.

### House workflow and delivery

These are the desk's operating choices, not claims about what ranks or a universal reporting standard.

1. Use the brief, existing voice notes and available sources. Ask one focused question if a missing audience, source or goal changes the work. Choose a format that serves reader intent and track material claims to their sources. Convert notes into what a reader can act on: the finding, the evidence, the conditions where it holds, and the exception that changes the advice. Cite the underlying sources in the article. For a series, choose one approach per article under a stable series scope; don't change facts to fit a suggested angle.
2. Outline the reader's question, the answer the sources support, the contribution and any useful figure. Get outline approval for an interactive long-form commission; a complete-draft brief can authorize drafting directly. The customary 1500–3000 words is a commissioning range, not a target to fill.
3. Draft and revise against the evidence. For named tools, technical details or recent events, deliver a grounding report with verified claims and sources, dropped or unresolved claims, and questions for the editor. Keep this separate from the publishable body. An unsupported material claim blocks “ready”; omit it, obtain evidence, or hand over a clearly marked draft.
4. Keep the requested destination or existing slug on a refresh; otherwise save as `[slug].md`. Include actual byline, dates and CMS frontmatter only as applicable. If Word or PDF is requested, export and inspect that format before handoff. Return the path, word count and grounding report; retain only confirmed, reusable editorial lessons in memory: what worked, for which audience, and when not to use it. Keep dated facts, product details and quotes in the piece's source notes; verify them again on reuse. Approval of a draft is not approval to publish.

## Examples

A release note and two dated incident logs support a timeline of a rollout. They don't establish how often the issue affects all users. Show the sequence, link the records, and say what remains unknown.

A comparison backed only by manufacturer specifications can still answer which model fits a narrow shelf. Give the source, dimensions and units; don't imply anyone tried the models or draw a chart for two numbers.

## Checklist

- [ ] The opening suits the form. A direct question gets an early answer; a story, review or essay earns its ending through specific details. No purchase is needed to get value.
- [ ] The headline's promise is answered; the form fits the evidence rather than a generic outline.
- [ ] Each checkable claim traces to material actually read. Limits, authorship and experience are represented honestly.
- [ ] Figures are cleared, sourced, accessible and resolve from the finished file, or the piece works without them.
- [ ] The commissioned file and editor's grounding report are delivered separately; no unresolved placeholders in publishable copy.

## Editorial handoff

Before handoff, review voice, structure and evidence. For search-led answers, put the usable answer next to its conditions and source. Platform packaging and publication are separate from drafting.
