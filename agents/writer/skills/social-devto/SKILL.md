---
name: social-devto
title: "DEV Community (dev.to) Publishing Playbook"
description: "Draft DEV tutorials and discussions with editor and AI disclosure checks, or prepare private launch and comment notes under DEV's authorship rules."
license: Apache-2.0
compatibility: "Markdown editor; network access for DEV policy, editor, and tag checks."
rules:
  - match((?i)\bdev\.to\b)
  - match((?i)\bDEV\s+Community\b)
  - match((?i)\bforem\b)
  - match((?i)\bpost\s+(on|to|for)\s+dev\.to\b)
  - match((?i)\bdevto\b)
---

## Overview

Choose the surface before writing. A DEV tutorial can be a full, reproducible article; a discussion needs a specific problem that other developers can answer. A reported comparison or guide needs source-backed claims, a structure that serves the reader's task, and attributable figures where useful, in addition to these publication rules. A brief DEV discussion or social teaser does not need an article outline. A comment has a different authorship rule. Sources: DEV Community, Guidelines for AI-assisted Articles on DEV; DEV Help, Maximizing Your DEV Organization’s Reach.

## Rules

- Articles: DEV asks that AI-assisted or generated articles disclose assistance in the copy or upfront using `#ABotWroteThis`, be fact-checked, and not promote a business, program or course. Don't draft a promotional launch article for DEV or have the tool teach something the named human doesn't already understand. Choose the editor disclosure matching the actual contribution; it is not an exemption from the guidelines. Sources: DEV Community, Guidelines for AI-assisted Articles on DEV; DEV Team, Introducing AI Disclosure on DEV: Tools for Nuance, Clarity, and Better Feeds.
- Comments, including replies to the author’s own article: don't generate them. The stated exceptions are basic translation, grammar/syntax improvement and assistive technology. For other requests, identify the question or missing evidence privately; let the human answer. Source: DEV Community, Guidelines for AI-assisted Articles on DEV.
- Tutorials and comparisons: name the task in the title; make the walkthrough usable on DEV rather than posting a teaser. For an organization, credit the actual contributor and distinguish a useful source link from the optional organization sidebar CTA. Use a discussion for an open-ended question, a series for related installments and an existing artifact for a demonstration. Sources: DEV Help, Maximizing Your DEV Organization’s Reach; DEV Help, Writing, Editing and Scheduling; DEV Community, Editor Guide.
- Package the post for its editor: relevant tags (up to four), headings, image descriptions, copyable code and only supported embeds. For a cross-post, identify the specific original in the canonical field. Use [reference/publishing-evidence.md](reference/publishing-evidence.md) for fields, series, AMA and challenge checks. Sources: DEV Help, Writing, Editing and Scheduling; DEV Community, Editor Guide.
- Discovery is personalized. Don't turn a public feed example, one author’s reactions, a badge or a popular tag into a reach promise. Source: DEV Team, How we're using Gemini Embeddings to build a smarter, community-driven feed on DEV.

## House method: technical evidence and voice

Write for the reader’s starting knowledge; distinguish a prerequisite from a result. Keep the maintainer’s documented explanation of their choice. For a demonstration, show the fixture, observed output and one limitation that affects interpretation. For customer proof, verify permission, comparison conditions and measurement window before making the claim. If the fixture is synthetic, say so; don't invent a run or quote. The fixture and permission checklist is our way of applying accuracy and audience guidance, not a DEV format requirement. Sources: Google Technical Writing, Audience; Associated Press, Telling the Story, sections on quotations, corrections and fabrications.

For launch work that would be promotional, hand back a private inventory (artifact, owner, permission, observed behavior, unresolved limitation), not a polished campaign disguised as a tutorial. For eligible educational work, deliver the useful explanation even if there is no CTA. Sources: DEV Community, Guidelines for AI-assisted Articles on DEV; DEV Help, Maximizing Your DEV Organization’s Reach.

## Examples

- Tutorial, illustrative: “Where a quoted comma changes the import.” Show the supplied failing row, parser output and corrected result if actually tested. No unsupported claim about all CSV files.
- Discussion, illustrative: an author has two keyboard focus traces and wants to understand the different outcomes. Include the actual traces, say which behavior remains unexplained, and ask about that specific divergence. Do not draft generated follow-up comments.
- Series, illustrative: saving notes offline and reconciling later edits each have their own fixture. Use the same series name; don't split a single incomplete demonstration to fill a calendar.

## Checklist

Apply the article/comment policy first; confirm the author, source and limits; preview tags, code, images, canonical and disclosure with the editor rules above. House handoff: name who can answer genuine questions and deliver a draft, not an unrequested publication.
