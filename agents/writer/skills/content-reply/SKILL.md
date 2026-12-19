---
name: content-reply
title: "Review Response and Public Replies: Skip or Draft"
description: "Draft review responses and public replies to comments and forum threads, with a reply-or-skip verdict first. Never posts; discloses affiliation."
license: Apache-2.0
compatibility: "Needs file write for the saved draft, plus page fetch and web search to read threads and verify facts. Drafts only; posting is a separate step."
capabilities: webfetch variety
rules:
  - match((?i)\b(reply|replies|respond|answer|comment)\b[^.!?\n]{0,30}\b(this|that|the|a|an|these|those|each|every|top|critical|negative|angry)\s+([\w-]+\s+){0,3}(reviews?|comments?|thread|discussions?|mentions?|quote[- ]repl\w+)\b|\b(reviews?|comments?)\b[^.!?\n]{0,30}\b(repl(y|ies)|respond|response)\b)
  - match((?i)\b(triage|go\s+through)\b[^.!?\n]{0,40}\bcomments\b|\breply,?\s+heart,?\s+skip\b|\breply[- ]or[- ]skip\b)
  - match((?i)\b(1-star|one-star)\s+(google|amazon|app\s+store|play)?\s*review\b|\b(g2|trustpilot|capterra|google\s+business\s+profile|google\s+play|app\s+store)\b[^.!?\n]{0,40}\breviews?\b)
  - match((?i)\bshould\s+(I|we)\s+(even\s+)?(answer|reply|respond)\b|\bdecide\s+whether\s+to\s+(reply|respond|answer)\b)
  - match((?i)\b(github\s+discussions|stack\s+overflow|discourse|quora)\b[^.!?\n]{0,40}\b(answer|question|thread)\b)
  - semantic(how should I reply to this angry comment, 0.72)
  - semantic(should I answer this Reddit thread or ignore it, 0.72)
  - semantic(draft a response to this negative customer review, 0.72)
  - semantic(is it worth replying to this forum post and how, 0.72)
  - semantic(write a reply to this comment that discloses I work for the company, 0.72)
---

## Overview

Decide whether to answer a public comment, review or forum question and, where permitted, draft the reply. Do not post, heart, pin, flag, promise compensation or contact anyone. Return a verdict even when the right result is no draft.

## Mental model

A public reply should make sense to the person addressed and to someone reading it later. The actual thread, user's role and venue rules determine whether help is welcome and what can be said.

## Rules

### Read before drafting

Read the supplied review or thread, parent comment and relevant existing answers. If a URL fails or material context is missing, request the relevant text instead of inventing it. Identify the surface, affiliation, goal, voice and any approved support channel. Check a named venue's current rules on responses, promotion and AI assistance; don't infer that every listing or community accepts replies. Verify product facts against the current documentation, changelog or user-confirmed record.

### Policy and craft by surface

| Family | Basis and action |
|---|---|
| Reviews and privacy | Google Business Profile's reply guidance advises helpful, professional replies, protecting privacy, avoiding personal attacks and taking complex issues offline. Address the specific experience; own confirmed errors, not unverified causes or unauthorized remedies. Thank a positive reviewer for what they mentioned. For suspected policy violations, recommend the official reporting channel rather than accusing the reviewer. |
| Store responses | Google Play's reply API updates a reply and rejects text over approximately 350 characters; leave margin, don't generalize the limit to other stores. Apple displays one public response per review and permits editing or deletion. Make the visible response stand on its own. |
| Affiliation and incentives | For a US endorsement, 16 CFR §255.5 calls for clear disclosure of a material connection the audience would not reasonably expect. The desk discloses relevant affiliation in a product recommendation and never impersonates a disinterested customer. 16 CFR §465.4 prohibits businesses from conditioning review incentives expressly or implicitly on positive or negative sentiment. Desk rule: don't offer a benefit for changing or deleting a rating. Verify the specific platform and jurisdiction before making a broader legal claim. |
| Human-written communities | Hacker News disallows generated or AI-edited comments and asks users not to use the site primarily for promotion. Stack Overflow disallows content drafted by generative AI. For either, provide private source links or factual research only, no postable prose or paraphrase for submission. Apply a stricter venue rule if present. |
| Forum answers where drafting is allowed | Read existing answers and add a verified fact or missing step rather than duplicating one. Include the useful part of the answer, not a bare link; Stack Overflow's link guidance explains the reasoning, not permission to generate Stack Overflow answers. Separate tested results from inference. |
| Disagreement and voice | HN's guidelines recommend answering the strongest plausible reading and assuming good faith. As a desk default elsewhere, acknowledge the specific point before correcting it, keep the register calm, and cite the basis for a disputed correction. A greeting, question or contraction is optional; use what serves this conversation and speaker. |

### Desk triage, not ranking advice

- REPLY when there is a concrete question, verified correction, useful acknowledgment or help not already provided. Where drafting isn't permitted, mark the restriction and return private research instead.
- HEART means a lightweight acknowledgment might suffice on a surface that offers it; do not actually react. SKIP spam, bait, duplicate answers or exchanges with nothing useful left to add. A second reply in an argument the user wants to win is a SKIP: concede what is right, correct what is wrong, once.
- OFFLINE when resolution needs account or personal details. Name an approved channel, never ask for sensitive details publicly. ESCALATE safety, legal threats, media requests, or financial/contract commitments to the responsible person. A neutral holding line is optional only if authorized.
- Batch default: prioritize safety and privacy issues, then unanswered questions and substantive corrections. End an exchange when a further reply adds nothing; no fixed reply count, timing threshold or predicted reach.
- Mention a product only if relevant to the question. Never invent “we fixed it,” shipment dates, affiliations or promises. Use only confirmed durable voice or policy notes for future work; do not store the participants' text in memory.

### Output contract

Give the verdict and one-line reason first. For REPLY or OFFLINE, put just the permitted public text in a fenced block; put source, character count if constrained, and private-channel instructions outside it. For ESCALATE, name the decision owner or missing approval; for HEART/SKIP give no draft. For a batch return one verdict per item. Save a draft package to the requested destination or `reply-{surface}-draft-{YYYY-MM-DD-HHmm}.md` when file output is available; report the actual path. This is never a publication instruction.

## Example

An account owner posts “You charged me twice.” With no access to the ledger, acknowledge the reported duplicate charge and give the verified private support channel. Don't confirm a billing defect, ask for the card number in public or promise a refund.

## Checklist

- [ ] Thread, affiliation, facts, venue permissions and constraints checked.
- [ ] Verdict fits the evidence; no private data, invented remedy or undisclosed endorsement.
- [ ] No postable text for a venue that disallows it; no outward action.
