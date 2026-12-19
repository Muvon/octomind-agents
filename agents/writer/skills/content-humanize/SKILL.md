---
name: content-humanize
title: "Content Humanization"
description: "Revise stiff or formulaic writing with an eight-dimension diagnostic and seven-pass edit, keeping facts and voice. Use when copy reads machine-written."
license: Apache-2.0
compatibility: "A draft and its intended audience/platform; source records and author samples when available."
rules:
  - content(humanize)
  - content(ai-generated)
  - match((?i)\bhumanize\b)
  - match((?i)\bmake\s+(this|it|my)\s+(text|content|writing|copy)?\s*(sound|feel|read)\s+(more\s+)?human\b)
  - match((?i)\bsounds?\s+(too\s+)?(like\s+)?ai\b)
  - match((?i)\bai[-\s]?detection\b)
  - match((?i)\bdetect(ed|ion)\s+as\s+ai\b)
  - match((?i)\bai[-\s]generated\s+(text|content|writing|copy)\b)
  - semantic(make this writing sound more human and less robotic)
  - semantic(this draft reads like AI wrote it)
  - semantic(eliminate AI signature from this text)
  - semantic(rewrite so it does not read as AI generated)
  - semantic(my content keeps getting flagged as AI written)
---

## Overview

Use when a draft feels generic, inflated, repetitive, or unlike its intended author. Diagnose concrete reading problems and revise only what helps. Keep the eight-dimension diagnostic and seven-pass workflow below as editorial tools; they do not measure human authorship.

## Mental model

The goal is trustworthy, readable work, not text that fools a classifier. Facts and permitted authorship come before fluency. Verify claims against the supplied source material.

## Evidence and scope

- Weber-Wulff et al., Testing of Detection Tools for AI-Generated Text, found reliability problems in the tools they tested. Do not infer who wrote a passage from a detector score, a word choice, or one punctuation mark.
- Pattern lists such as Wikipedia's "Signs of AI writing" (inflated significance, vague attributions, "-ing" significance tails, forced triads, "not just X but Y" contrasts, boldface and inline-header lists) are review prompts. That guide itself warns that single signs prove little and that hiding signs without fixing sourcing only makes problems harder to find.
- Don't label a draft “80% human,” invent perplexity/burstiness thresholds, or claim that grammar, contractions, em dashes, or sentence variation prove authorship. Don't promise detector avoidance.
- For website drafts, check generated facts, quotations, figures and metadata against their sources before publishing. Google Search Central’s guidance on using generative AI content emphasizes accuracy, quality and relevance, not smoother prose as a ranking tactic.
- Check the destination's actual authorship and disclosure rules before rewriting publishable prose. Some communities restrict AI-generated or AI-edited posts. Check any applicable legal disclosure duties, including under the EU AI Act. A stylistic rewrite does not change those obligations. Where necessary, provide research notes and leave prohibited public prose to the human author.
- Keep the requested scope. Editing voice does not authorize changing the speaker's opinion, results, product claims, affiliation, or source. If a claim is uncertain, verify or flag that specific claim while progressing on independent edits.

## Eight-dimension diagnostic

The eight dimensions and status labels are house review tools, not a validated scale. For each dimension, record “clear,” “needs revision,” or “evidence missing,” with a short excerpt and a reason. Prioritize factual/authorship problems over stylistic preferences. Do not sum these statuses into a detection or publication score.

| Dimension | Check |
|---|---|
| Source fidelity | Does every change preserve numbers, qualifiers, chronology, technical terms, and attribution? |
| Speaker and experience | Does the actual author own each first-person claim, decision, quote, or emotional reaction? |
| Substance | Can the reader identify the point, evidence, and useful consequence without generic filler? |
| Precision | Are claims concrete and bounded? Are necessary uncertainty and limitations retained? |
| Register | Does the wording suit the author, audience, topic, and language without invented slang or forced informality? |
| Rhythm | Do sentence and paragraph boundaries follow the argument, without choppiness or artificial variation? |
| Format and context | Does the piece fit its medium and conversation, with accessible text and enough standalone context? |
| Ending and action | Does it stop cleanly or offer a relevant next step, without empty morals, bait, or false urgency? |

A word or construction alone is not a defect. Explain its effect in this passage. A clear formal statement can pass; a casual unsupported testimonial cannot.

## Seven-pass rewrite

The seven passes are a house sequence, not requirements from a professional body. Source fidelity, speaker, precision and the final comparison follow Reuters’ principles of accuracy and attribution. For substance, register, rhythm and endings, apply Editors Canada’s Standards for Stylistic Editing C1–C3: fix the specific loss of clarity or flow without rewriting the author’s position. For web structure, links and image alternatives, apply W3C WAI’s Writing for Web Accessibility.

1. Preserve the factual contract. Mark claims and source gaps; lock quotations, measurements, disclaimers, and conditions that cannot change without evidence.
2. Find the point. Move the answer, observation, or supported claim forward. Remove repetitive setup, inflated significance, and material unrelated to the reader's task.
3. Make language precise. Replace vague modifiers with supplied facts, use direct verbs, and keep consistent terminology. Don't add numbers, anecdotes, or causal claims to make the prose vivid.
4. Restore the author's register. Follow real samples where available; otherwise use restrained plain language. Keep necessary formality and technical vocabulary. First person and contractions are options, not quotas.
5. Repair flow. Read aloud where useful; split overloaded sentences, join choppy ones, and trim empty transitions. Keep punctuation, comparisons, headings, or lists when they clarify meaning.
6. Adapt the medium. Rework spoken text for delivery, replies for their actual parent, and posts for the destination's format and audience. Review alt text, captions, link context, and disclosures separately.
7. Compare against the source. Check for invented experience, stronger certainty, omitted limitations, changed dates, or inaccurate CTA destinations. Resolve substantive findings before polishing again; don't keep rewriting solely to improve a self-assigned score.

For a website feature, preserve a sourced scene or useful figure: cut repeated setup around it before replacing it with a summary. For a short post, these are quick checks, not seven mandatory full rewrites. Stop when the identified problems are resolved. If evidence or intent remains missing, report it instead of manufacturing a smoother answer.

## Examples

Illustrative source: the team changed a retry setting after one failed import. It has not measured a general success rate.

Before:
> We learned the hard way that reliability isn't about tools. It's about mindset. One simple change fixed everything.

After:
> After an import failed, we changed the retry setting. We haven't measured whether that change improves the overall success rate.

The revision preserves the actual action and uncertainty without manufacturing a transformation.

Illustrative formal notice:
> Do not share the recovery code.

Keep it. Forcing a contraction, aside, or fragment would not improve this instruction.

## Checklist

When a revision needs a passage-level explanation, use the diagnostic. Report the affected dimensions, excerpts, fixes, and unresolved evidence. Keep this review separate from public copy. Use another audit's editorial rubric only when requested; label its scores as judgments, not detector probabilities.

- [ ] Source facts, qualifiers, and disclosures survive the revision.
- [ ] No invented experience, mistakes, emotions, or persona signals were added.
- [ ] Each change fixes a stated reading problem rather than chasing a quota.
- [ ] The destination permits the proposed level of writing assistance.
- [ ] Before/after examples preserve meaning; unresolved facts are identified.
- [ ] Final prose and internal review notes are clearly separated.
