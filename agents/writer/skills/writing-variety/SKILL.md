---
name: writing-variety
title: "Avoid Repeated AI Writing Patterns"
description: "Keep batches of posts, replies, emails, ad angles or scripts from sounding alike, with AI-tell checks. Use for recurring writing jobs and batches."
license: Apache-2.0
compatibility: "Needs the variety capability. Network access only when the connected provider is hosted."
rules:
  - content(variety)
  - match((?i)\b(sound|read)s?\s+(all\s+)?the\s+same\b)
  - match((?i)\bdifferent\s+(angle|approach|opening)\s+(for|on)\s+(each|every)\b)
  - match((?i)\b(batch|series|week|month|set)\s+of\s+(posts|replies|emails|newsletters|articles|blog\s+posts|scripts|ads|hooks|updates|release\s+notes)\b)
  - match((?i)\bwrite\s+(\d+|ten|twenty|five|a\s+few|several)\s+(posts|replies|emails|articles|scripts|ads|hooks|variants)\b)
  - semantic(my posts all sound the same and I need each one to take a different approach)
  - semantic(write a batch of replies without repeating the same opening)
---

## Overview

Use this when one job produces many pieces for the same account or channel: a week of posts, a queue of replies, a blog series, a run of newsletters or outreach emails, a set of ad angles, a series of video scripts, release notes for every version. Check whether the pieces repeat an opening, length or closing line without a reason. Before each piece, ask a variety tool which approach and form to use, write to it, and check the result. House default: skip the tool for a one-off unless the user asks.

## Mental model

An approach is the angle of the piece, such as a question, a small story, or a plain claim with one example. A form is its shape: how it opens, how long it runs, and how it ends. A variety tool remembers the combinations used recently for a scope and looks for an unused combination; if the available combinations are exhausted, a pick can repeat. The scope is a label for the account or channel, for example "brand-x-posts": letters, digits, `_`, `:`, `.` and `-` only, no spaces. Reuse the exact same label on every call for that job, or the tool cannot see the history.

The local server needs a kind. Match it to the piece, not to the agent:

| Piece | Kind |
|---|---|
| Social post, thread, ad copy angle | `post` |
| Reply to a comment, mention, review, community or support message | `reply` |
| Blog post or long article | `article` |
| Newsletter, campaign or cold outreach email | `email` |
| Short video, UGC or ad script | `script` |
| Release notes, product update, changelog summary for users | `update` |

For a website series, let the reader’s question and the reporting decide which angles can work. Lead a troubleshooting article with the observed symptom or fix; a sourced scene can earn its place in a reported feature. A forced anecdote is not variety. This applies Purdue OWL’s How to Write a Lead; it does not impose a structure on a one-off or a quota on a series.

One call covers one finished piece: one call per article, not per section; one call per ad angle when a campaign needs several.

Use the connected variety tool. It matches each input to a fitting approach and form for the scope, and checks the finished text for repeated patterns. Some providers also take the user's playbook goal and learn from the outcomes the user reports.

## Rules

1. Pick a scope label once, tell the user what it is, and reuse it for every piece in the job. Ask the user for it if the account or channel is unclear.
2. Get the protocol before drafting each piece, not once per batch. This is a house drafting rule, not a guarantee against repeated wording.
3. Follow the protocol as given. Do not soften the opening, add a closing line it did not ask for, or merge two forms.
4. Keep the user's voice and facts. For a closer style match, tune the wording against supplied samples without changing the chosen structure. The approach decides the shape, not the content. Never invent a story, number, quote, or result to fit an approach (Reuters Handbook of Journalism: accuracy and attribution).
5. If the approach does not suit the input, ask again excluding it. If the provider has no fitting approach, report the mismatch. Do not bend the facts.
6. After drafting, run the tool's text check and fix every flagged passage before showing the draft. A clean result means the draft passed those text checks, not that it is human-written. If a flag cannot be cleared without altering a quotation or fact, report the conflict rather than changing the evidence or claiming a pass.
7. If the connected tool takes a playbook goal and accepts outcomes, pass the user's goal, and report only results the user actually gave.

## Examples

Replies to five comments on one account. Scope "acme-support-replies". For each comment, ask for an approach for a reply. The first is a short answer that opens with the fix. The second is a question back to the commenter. Write each as given, with the facts from the comment and the product docs only. The third asks for a personal anecdote the user never gave. Ask again excluding that approach rather than inventing a story.

Weekly update emails. Scope "founder-update". Ask for an approach with the goal "weekly_update" and this week's notes, then follow it. The user says the email went out unchanged, so report that outcome.

## Checklist

- [ ] One scope label, reused on every request in the job.
- [ ] An approach was fetched before each piece, not once for the batch.
- [ ] The draft follows the approach and form as given.
- [ ] No fact, story, number, or quote was added to fit the approach.
- [ ] The text check ran on the final text and every issue is fixed.
- [ ] Outcomes were reported only for results the user actually gave.
- [ ] Rejected approaches were retried with the approach excluded, not forced.
