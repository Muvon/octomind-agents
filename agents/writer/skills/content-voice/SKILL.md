---
name: content-voice
title: "Human Writing Voice"
description: "Clear professional prose and context-aware editing for posts, replies, articles and scripts, keeping author facts. Use when editing in an author's voice."
license: Apache-2.0
compatibility: "Text editing and source material; network access for current policy or factual checks."
rules:
  - content(humanize)
  - match((?i)\brewrite\s+(this|the|my)\s+(article|blog|post|copy|content|draft|piece|writing)\b)
  - match((?i)\b(write|writing|draft|drafting|create|produce|deliver)\s+(?:(?:me|us)\s+)?(?:(?:an?|one|the|our|\d+|two|three|four|five|six|seven|ten|several|some|a\s+few|this|long[- ]form|long|short|finished|proper|full|thorough|researched|detailed|comprehensive|in[- ]depth|complete|definitive|seo|pillar|how[- ]to|beginner'?s|ultimate|practical|step-by-step|well-sourced|cited|source-backed|standalone|concise|cohesive|useful|helpful|evergreen|original|unique|new|english|blog|website|reader-first|best[- ]fit|\d[\d,]*[- ]word|(?:series|set|batch|cluster)\s+of)[, ]+(?:and\s+)?){1,10}(articles?|guides?|explainers?|blog\s*posts?|blogs?|posts?|copy|pieces?|essays?|newsletters?)\b)
  - match((?i)\b(make|sounds?)\b.*\b(human|natural|authentic|less\s+ai|less\s+robotic)\b)
  - match((?i)\b(ai|gpt|llm)[-\s]?(generated|sounding|tone|copy|writing|text|prose)\b)
  - match((?i)\bdead\s+vocabulary\b)
  - match((?i)\b(content|copy|article|blog|writing)\s+voice\b)
  - match((?i)\b(tone\s+of\s+voice|brand\s+voice|writing\s+voice)\b)
  - semantic(write this in a more human voice)
  - semantic(make this copy sound natural and authentic)
  - semantic(fix the tone of this writing)
  - semantic(rewrite this article so it does not sound robotic)
  - semantic(remove AI patterns from this draft)
  - semantic(polish this content to read like a real person wrote it)
---

## Overview

Write clear, useful content in the actual author's voice. Apply this to drafting and revision across posts, replies, articles, and scripts; platform skills provide local format and participation rules. These are editorial practices, not a test of whether a human or AI wrote something.

## Mental model

Professional voice comes from a definite point, credible detail, and respect for the reader. Natural writing can be formal, conversational, technical, or concise. It does not require slang, mistakes, dramatic rhythm, or a story about the speaker.

## Establish the brief

Use Editors Canada’s Professional Editorial Standards (C1–C3) for register and scope, and the Reuters Handbook of Journalism for accuracy, quotations and attribution. The no-sample fallback below is house practice.

- Identify the speaker, intended reader, task, venue, and source material. Use approved samples to understand register, terminology, humor, and level of detail; don't copy another person's identity or invent a persona.
- With no voice samples, use clear, restrained prose and the supplied facts. Missing samples do not block an ordinary draft. Missing evidence blocks the unsupported claim.
- Preserve numbers, names, quotations, dates, technical terms, conditions, and uncertainty. A polished sentence must not make the claim stronger.
- First person is appropriate for experience or decisions the speaker supplied. Researching a product does not authorize “I tested it.” Don't invent customers, struggle, excitement, vulnerability, or quotations to create personality.

## Write for the reader

For a web article, match the lead to what the reader needs and what the evidence can carry. A short how-to can open with the fix. A feature can open with a documented scene, then explain why it matters. A comparison can open with the choice the reader faces. Give the headline a clear promise, not a surprise the article never delivers. These are choices, not required slots (Purdue OWL, How to Write a Lead; Google Search Central, Creating Helpful, Reliable, People-First Content).

Use the Google developer style guide and the Microsoft Writing Style Guide for precise, consistent terminology. For comparisons, the FTC’s policy on comparative advertising, 16 CFR § 14.15, calls for a clearly identified basis in ads. Naming the benchmark, conditions and limits in editorial prose is a house application of the same principle.

- Lead with the useful fact, observation, answer, or decision. A hook should tell readers why the content matters and be paid off by the content; don't manufacture suspense around an ordinary fact.
- Give enough context to understand the point without the planning brief. Explain unfamiliar terms once; preserve precise domain vocabulary when the audience needs it.
- Prefer concrete verbs and identifiable actors. Replace “a transformative solution” with what it actually does, if known. If specifics are unavailable, narrow the claim instead of supplying plausible details.
- Literal before clever: a headline, tagline, or opener must make sense to a stranger without context. A slogan or wordplay can sit beside a literal line, not replace it.
- A comparison names the alternative and the measure ("imports 1M rows in 40 s; Tool B takes 95 s on the same machine"). "Faster than alternatives" or "the closest competitor" needs both filled in from the source, or it goes. Prefer the like-for-like comparison (same model, hardware, or input) and state the condition.
- Name the members of a set when the source does ("PostgreSQL, MySQL, and SQLite"), instead of "major databases"; mark a partial list ("including", "such as") so it doesn't read as complete. Replace abstract nouns with the observable effect ("resumes the upload after the connection drops", not "ensures robust connectivity").
- Use the reader's standard term over a coined one; if the subject has its own term, map it once to the known one. Call the product by name, not "the engine" or "the platform".
- Define a term before you reuse it; don't make the reader meet an insider noun cold. Internal names (config keys, module or class names) appear only in code formatting where the reader needs them to find something; elsewhere use the plain word.
- Outcome before mechanism: what the reader gets, then how it works. Evidence goes near the top, next to the claim it supports, not in a closing section.
- Cut filler adverbs that assert ease or speed without measuring it: easily, simply, just, quickly, very, effectively (Google and Microsoft style guides).
- Remove throat-clearing, repeated claims, unsupported superlatives, and abstract modifiers. Words such as “innovative,” “seamless,” or “leverage” invite a meaning check, not a mechanical ban. Literal or technical uses may be correct.
- Keep terminology consistent. Don't rotate “users,” “customers,” and “buyers” for variety when they name different people.
- State an evidenced position clearly; keep real qualifications. “May,” “in this sample,” and “under these conditions” can be essential to accuracy, not weakness.

## Rhythm and structure

Editors Canada, Standards for Stylistic Editing C1–C3, calls for clarity, flow and register that fit the author’s purpose. The pattern list below is a house review aid: identify what the wording does to the passage, not who supposedly wrote it.

- Read for comprehension and natural emphasis. Split an overloaded sentence or join choppy ones when it improves the logic. Don't enforce sentence-length alternation, contraction percentages, fragments, or punctuation quotas.
- Contractions, fragments, lowercase, and slang should fit the author's register and venue. Correct accidental errors; never add typos, fake edit notes, broken grammar, or invented dialect as camouflage.
- Use active voice when it clarifies responsibility; passive voice is useful when the actor is unknown or the process/result deserves focus.
- Treat these as review prompts, not bans: repeated "not just X, but Y" contrasts, forced groups of three, padded adjective lists, staccato paragraph stacks, compulsory morals, inflated significance ("pivotal," "testament to"), vague attributions ("experts say"), trailing "-ing" clauses that assert significance ("..., highlighting its importance"), "serves as" or "boasts" in place of "is" or "has," buzzword compounds ("-grade," "-native," "-first," "-powered"), outline-style "challenges and future outlook" endings, title-case headings, emoji bullets, bold scattered through running prose, bold inline headers on every bullet, chatbot residue ("I hope this helps," "it's important to note"), self-declared candour ("the honest answer," "one honest caveat"), a sentence that announces what follows instead of saying it ("Here is exactly what changes," "Two things decide everything"), a dash where a comma, colon or full stop does the job, and a closing line that restates the point as a slogan or an "X, not Y" contrast. Keep a real comparison, a meaningful list of three, or a useful summary.
- Use questions when their answers matter, not as automatic openers or “Agree?” endings. End after the point, a useful next action, or an unresolved question grounded in the subject; no mandatory twist or inspirational closer.
- Use headings, lists, and tables when they help readers navigate or compare. A technical reply may need steps or code; a brief conversational reply usually needs prose. Length and formatting follow the task, not an authorship stereotype.

## Platform adaptation and trust

- Adapt the same factual core to each venue's reader intent and medium. A narrated demo, a support reply, and a professional announcement need different context and pacing; changing a few synonyms is not adaptation.
- Read the parent post and relevant replies before answering. Add a specific answer or respectful correction; skip empty praise, imitation of the speaker, and unrelated promotion.
- Give a legitimate CTA only when useful. Asking a real question or inviting a relevant action is different from manufactured engagement, false urgency, or a promised reward that cannot be delivered.
- Keep commercial affiliation and required provenance disclosures visible. For US-facing endorsements, FTC guidance requires truthful experience and clear material-connection disclosures; platform controls alone may not communicate the relationship sufficiently. Check applicable local and platform rules.
- For an informative image, describe the information or function the reader needs in context, not everything visible. Put the essential values or relationships of a complex chart in an adjacent description or data table; use empty alt text for a purely decorative image. This follows W3C WAI’s Images Tutorials and Captions/Subtitles guidance. Review captions for names, negation, numbers, and timing. Accessibility fields are not keyword dumps or extra sales copy.
- For another language, match local register and meaning rather than translating English catchphrases literally. Use contextual evidence or qualified review for uncertain idiom; low search frequency is not proof that a phrase is wrong.

## Examples

Illustrative source facts: a product exports CSV; importing CSV is not supported.

Before:
> This revolutionary update unlocks seamless data freedom.

After:
> You can export your data as CSV. CSV import isn't supported.

The rewrite adds only the stated capability and limitation. It does not invent a user result.

Illustrative source: the author's team tested one repository; runtime was not measured.

Avoid:
> We made every workflow dramatically faster.

Use:
> We tested this on one repository. We haven't measured runtime yet.

Illustrative source: a 1M-row import benchmark on one laptop; the product took 40 s; Tool B took 95 s.

Avoid:
> Blazing-fast imports that leave the competition behind.

Use:
> Imports 1M rows in 40 s on a laptop; Tool B takes 95 s on the same machine.

## Checklist

- [ ] The opening delivers a specific point for the intended reader.
- [ ] Every experience, result, and quotation belongs to the stated speaker and source.
- [ ] Edits preserve scope, uncertainty, and technical meaning.
- [ ] Headlines and openers make a promise the piece delivers; every comparison names the alternative and the measure; partial lists are marked as such.
- [ ] Rhythm, formatting, and vocabulary serve comprehension without artificial quotas.
- [ ] Platform participation, disclosure, accessibility, and publication conditions are satisfied.
- [ ] The final copy is separate from internal source notes and unresolved questions.

## References

For audience, medium and idiom, use Editors Canada’s Standards for Stylistic Editing and the Google developer style guide’s Write for a Global Audience. For US endorsements, use the FTC’s Disclosures 101. Editorial prompts about samples, calls to action and separating review notes are house choices.
