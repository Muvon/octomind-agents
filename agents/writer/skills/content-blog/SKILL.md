---
name: content-blog
title: "How to Write a Blog Post: Opinionated Short-Form"
description: "Write a short website post from a documented observation, sourced update or opinion. Use for blog briefs that need one clear, defensible takeaway."
license: Apache-2.0
compatibility: "Needs web search and page fetch for quick research. Saves Markdown to the working directory."
capabilities: webfetch variety
rules:
  - match((?i)\b(write|draft|create|produce|deliver|give\s+me|turn\b[^.!?\n]{0,60}?\binto)\s+(?:(?:me|us|a|an|the|our|short|brief|new|weekly|company|website|opinionated|reaction|punchy|practical|useful|\d+|two|three|four|five|several|a\s+few|(?:series|set|batch)\s+of|\d{2,4}[- ]word)\s+){0,6}(blog\s*posts?|website\s+posts?|opinion\s+(columns?|essays?))\b)
  - match((?i)\b(write|draft|produce|create|give\s+me|do)\b[^.!?\n]{0,40}\b(opinionated|punchy|spicy|contrarian|snarky|strong\s+opinion|hot\s+take|reaction)\b[^.!?\n]{0,30}\b(blog|column|essay|post|piece|take)\b|\b(hot\s+take|opinion\s+piece|reaction\s+(post|piece|blog))\b)
  - semantic(write a short opinionated blog post with a strong hook, 0.72)
  - semantic(turn this idea into a punchy blog post, 0.72)
  - semantic(draft a short blog post with a clear opinion about this, 0.72)
  - semantic(write a four hundred word post for our company blog, 0.72)
---

## Overview

Write a website post with a point of view and enough reporting to defend it. Deliver Markdown in the author's voice. A reported long read needs deeper sourcing and structure. A feed post, caption or thread is social copy, even at the same length. If asked to revise an existing piece, preserve its voice and edit only within scope.

## Mental model

An opinion is the conclusion the author draws, not permission to invent the premises. The reader should be able to disagree with the take and still trust the account of what happened.

## Rules

### Make the post worth the reader's time

- Read the opening without the title. Would someone new to this topic know what the thing is, why someone might care and what draws them onward? Replace an abstract instruction with the moment the reader faces. Instead of “Limit context exposure,” try “Your colleague needs the agreed price. Should they also see the most you were willing to pay?”
- Follow the thread the opening starts. A personal essay can return to an image with a different meaning; a humor piece can land a joke without explaining it. Use only supplied experience for first-person accounts. Read the last sentence of each section into the next opening. If the reader would ask “How did we get here?”, supply the missing reason or move the section. Cut the second explanation, not the detail that makes the first one understandable. Leave the reader with the answer, not an obligatory pitch.

Settle these before drafting. Search placement is worked on afterwards and never replaces them.

- Finish this sentence: after reading, the reader can do or now knows something the posts already ranking for the topic do not give them. Google's people-first questions ask whether a page adds value beyond the other results and whether a reader would bookmark it or send it to a friend. With no answer, change the angle or say the post is not worth publishing.
- Give a direct answer early when one was promised. A story can unfold; an essay can discover its point in the telling. Establish the stakes or voice early instead of announcing a lesson.
- Choose a telling detail that belongs to this piece: a line from the work under review, a documented moment in a match, or a worked example in a guide. Label invented illustrations.
- Say something the reader did not know or could disagree with (Paul Graham, "How to Write Usefully"). Cut a paragraph any competitor could publish unchanged, and a closing FAQ or summary that repeats the post.
- Ask what lingers after the last line. Recognition, delight and a better question count as much as a practical answer.
- State a limit once, where it changes the reader's decision; checking notes go in the editor's handoff. Don't write as a "we" with habits nobody supplied.
- Read for rhythm and meaning. Cut accidental echoes; preserve a deliberate callback, contrast or refrain.
- A product appears where it does part of the job, after the reader can do the job without it. A later keyword pass may change the title and headings; it does not move the payoff down or pad the post.

### Choose the lead and voice

- Name the reader and the specific question or decision at stake. Use the announcement itself for a reaction, a real detail from the author's notes for a field report, or the verdict for a practical question. If an anecdote opens the post, show why it matters; no obligatory hook or prescribed sequence.
- Prefer language this audience uses, descriptive headings where useful, and less throat-clearing. House voice choices: follow supplied samples, keep terms consistent, and let the author sound measured, funny or blunt as the material warrants. Contractions, first-person openings and fragments are choices, not proof of human authorship. If the opening or closing fits any topic unchanged, try the concrete detail or consequence instead.
- For a search-led post, choose the format that lets a reader finish the task their query implies. Google’s people-first guidance favors useful original information, not a preferred word count. Google's guidance on title links and snippets calls for descriptive titles and useful summaries, not keyword repetition or fixed character counts.

### Report the premises; attribute the take

- AP’s News Values and Principles distinguishes verified reporting from rumor and requires precise quotations. Check the statement, quote, number, link, version or price against material actually read. Search can locate the source; familiarity or a snippet cannot verify it. Attribute reported positions, keep qualifications, distinguish inference from fact, and don't turn someone else's experience into “I tried it.”
- If the post claims a test, ask what the reviewer actually tried and what record shows the result. Use the supplied log, image or account; without it, label a comparison of published claims as such, once. Give truthful authorship and an explanation of the process when it matters.
- An image should help the reader see the point: for example a real screenshot next to the sentence about a changed setting. Use a cleared asset; verify the licence and credit requirements (for example CC BY 4.0). A diagram can explain an idea but must not masquerade as a screenshot. Say in alt text what the reader should notice. For a complex graphic, add a short text alternative plus the essential values or relationships nearby. Identify the chart’s data source; use a small table or prose if easier. Don't embed a promised image that doesn't exist.

### House workflow and delivery

These are editorial procedures, not findings about reader engagement.

1. Read the brief, any voice samples and author material. Ask once if the audience or evidence gap matters. With no defined audience, write for an interested nonspecialist. Start with a few targeted searches for the claim and its strongest counterexample, not a quota of surprising facts. If verification fails, request a source, narrow the statement or cut it. Let the evidence shape the piece. Cite factual claims where they appear; do not turn a scene or reflection into a lesson.
2. Draft without an outline approval. The usual 600–1500 words is a commissioning range; follow the brief and stop when the point lands. For recurring posts, vary the approach under a stable series scope; decline a proposed shape that would require invention.
3. Read for accuracy and voice. On revision, fix the requested passage without flattening the rest. Keep missing-asset notes and unresolved claims in the editor's handoff, not publishable copy. If essential evidence is missing, deliver as a draft, not ready to publish.
4. Save to the requested path or `[post-slug].md`; use site frontmatter if requested. Return the post or the artifact handoff required by the workflow. Keep confirmed audience or voice lessons in memory with their context, not the post or a time-sensitive claim. Publishing requires separate approval.

## Examples

A reader deciding whether to update needs the change, its consequence and a link to the release notes. A personal essay about the same change might open with the author's documented workaround. Neither needs a stock hero image; an actual before-and-after screen is useful if the change is hard to spot.

## Checklist

- [ ] The lead gives this audience a reason to read and the ending delivers on it, whether through insight, feeling, humor or a usable answer.
- [ ] The take belongs to the author; its factual premises, quotes and tests have identifiable sources.
- [ ] The lead and ending fit this post; neither imitates a human voice with invented quirks or experiences.
- [ ] Each image earns its place, resolves, is cleared and has the appropriate text alternative.
- [ ] The saved Markdown matches the brief and contains no editorial placeholders presented as finished work.
