---
name: slide-decks
title: "Markdown Slides with Marp: Decks to PDF and PowerPoint"
description: "Marp markdown slide decks with a bundled theme, linter and overflow check, exported to PDF, HTML or PowerPoint. Use when a deck must ship as a file."
license: Apache-2.0
compatibility: "Requires: python3, Node.js (npx), and Chrome, Edge, Chromium, or Firefox (the installer adds Playwright's Chromium when none is present). Editable PPTX also needs LibreOffice. macOS/Linux."
capabilities: shell slides image-gen
rules:
  - content(marp)
  - match((?i)\b(slide\s*deck|pitch\s*deck|pptx|powerpoint)\b)
  - match((?i)\b(slides?|deck|presentation|keynote)\b) match((?i)\b(build|make|draft|write|design|outline|review|render|export|convert|present|turn)\b)
  - semantic(turn this document into slides, 0.72)
  - semantic(make a pitch deck I can send as a PDF, 0.72)
  - semantic(export my marp deck to powerpoint, 0.72)
  - semantic(build a slide deck from this outline and export it, 0.72)
---

## Overview

Deliver the requested presentation files, not only a Markdown outline. Build around what the audience must understand or decide, then inspect the rendered slides and the format the recipient will actually open.

## Mental model

For an evidence slide, try a sentence headline that states the message and a visual that supports it. Michael Alley's “Research Papers on the Assertion-Evidence Approach” describes studies in engineering and science presentations, not a law for every genre. A section divider, discussion question or demonstration need not make an assertion.

## Rules

### Build a story for this room

- Write the audience, occasion, time slot and intended outcome on the outline. Read the proposed titles in sequence: what supports each, and what can be removed? For document conversion, extract the argument and evidence rather than copying paragraphs. If the user requests outline approval, stop at that deliverable.
- Choose a format deliberately. House defaults: a talk deck puts explanation in notes; a send-ahead must make sense without narration; a hybrid can add an executive summary and a sourced appendix. For a decision, lead with the ask and end with the action/owner. For teaching, try need → concept → example → practice. These are editorial structures; test them by having someone state the decision or learning point from the slides.
- Don't derive slide count from a fixed pace. Rehearse against the actual slot including questions or demonstration time; mark what can be skipped. If reviewing a deck, identify the first slide where the argument, evidence or next step is unclear and propose a concrete fix.

### Put evidence on screen

- Keep the statement, evidence and units together. For data graphics use the UK Office for National Statistics' “Choosing a chart type” and “Chart text”: bars compare categories, lines show change over time; title the point, label axes and cite the data. Use a table if the reader needs exact values. Keep enough precision for the decision. Do not invent a source, figure, quotation or apparent piece of photographic evidence.
- Use an illustration only when it explains something. For generated images, use descriptive text in the deck itself rather than relying on lettering inside an image. Preserve meaningful labels when highlighting a series; don't make color the only distinction.
- Apply WCAG 2.2 SC 1.1.1, 1.4.1 and 1.4.3 to web output: provide a text alternative for meaningful images, never rely solely on color, and use at least 4.5:1 contrast for normal text, 3:1 for large-scale text, subject to the criterion's exceptions. Use these as design checks for other outputs, not a PDF/PPTX certification. Inspect the exported file: image-based slides need an accessible alternative if the audience needs selectable or screen-reader-readable content. Check legibility at expected viewing distance; a CSS pixel size is not proof.

### Author with Marp and the bundled theme

Tool basis: the `slides` capability installs `slide-deck`; the bundled `scripts/deck.py` defines its flags, lint thresholds and overflow check. `assets/octo.css` defines its classes, accent and 30 px base body size. For syntax consult Marpit “Directives”, “Image syntax”, and Marp CLI's format help. Use local, trusted image files because this wrapper permits local-file access.

| Task | Syntax or tool |
|---|---|
| Start an outline-backed deck | `slide-deck new deck.md --title "Approve the pilot"`; separate slides with a line containing `---` |
| Style one slide or subsequent slides | `<!-- _class: lead -->` vs `<!-- class: dark -->`; theme classes include `lead`, `divider`, `stat`, `quote`, `cols`, `dark` |
| Add notes, footer, accent | Non-directive HTML comment for notes; use front matter for `footer:` and a YAML block scalar for `style:` containing `section { --octo-accent: #2563eb; }` |
| Place an image | `![w:900 Defects fell after the release](trend.png)` or `![bg right:40%](photo.jpg)` for a decorative side image. Provide the meaning in text if a background conveys information. |
| Big figure or comparison | `stat`: use `##` for the number and `#` for its meaning; `cols`: heading followed by exactly two blocks (two lists can use different list markers) |

### Render and review

```bash
slide-deck lint deck.md --mode talk
slide-deck render deck.md --mode talk --png --notes
```

Use `--mode read` on both commands for a send-ahead. The local linter flags over 40 body words for talk or 90 for read, more than six bullets, more than seven table rows, some topic-like or long titles, missing notes on talk content slides and missing alt text on inline images. These are review flags (`cmd_lint`), not empirical comprehension thresholds; fix each or state why the exception works.

The default PDF has outlines. Add `--html` for browser delivery, `--notes` for text notes, `--png` for visual review, `--pptx` for PowerPoint slides rendered as images. Marp CLI documents `--pptx-editable` as experimental, requiring LibreOffice, with lower fidelity and no presenter notes. Open the actual requested format before claiming it is ready.

Inspect the PNGs in `deck-png/` for hierarchy, crop, margins, contrast, unreadable labels and overflow. The `octo` overflow check looks for ink near the bottom margin; it warns rather than proving nothing is clipped. For another theme, or a preview you couldn't open, name what still needs visual review. Put detail in the notes or appendix, split a complex visual across slides or resize it, then re-render.

## Examples

- “Churn overview” → “Departures cluster in month two”, with a labelled cohort chart and its source, but only if the actual figures support that statement. Otherwise use an honest question.
- A chart fits the PDF but its labels blur on the projector → rebuild it around the comparison, put the full table in the appendix and inspect the new preview. Don't declare victory from a clean lint run.

## Checklist

- [ ] Titles and evidence support the requested outcome; examples, photos and charts do not pass off invented facts as evidence.
- [ ] Mode fits the delivery, notes or standalone detail are present, and timing is rehearsed or identified as an estimate.
- [ ] Lint findings resolved or explained; requested files rendered and visually inspected or marked unreviewed.
- [ ] Text alternatives, color, contrast and the actual format's accessibility limitations are addressed.
