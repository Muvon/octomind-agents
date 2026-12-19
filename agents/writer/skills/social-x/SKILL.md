---
name: social-x
title: "X (Twitter) Publishing Playbook"
description: "Write and revise X (Twitter) posts, replies, threads and launch proof in the author's voice. Use when drafting for X, from announcements to reply plans."
license: Apache-2.0
compatibility: "Text editing; network access for source checks and a signed-in X session for account-specific format validation."
rules:
  - match((?i)(?:^|\b(?:draft|write|compose|rewrite|revise|edit|prepare|create|review|plan|adapt|make|into)\s+)(?:(?:an?|the|my|our|me|us|this|some|new|short|launch)\s+){0,3}(?:x|twitter)\s+(?:post|reply|thread|bio|launch|quote|replies)s?\b)
  - match((?i)(?:^|\b(?:draft|write|compose|rewrite|revise|edit|prepare|create|review|plan|adapt|make|into)\s+)(?:(?:an?|the|my|our|me|us|this|some|new|short|launch)\s+){0,3}(?:post|reply|thread|bio|launch|quote|replies)s?\s+(?:on|to|for|in)\s+(?:x|twitter)\b)
  - match((?i)\b(?:adapt|rewrite|repurpose)\s+(?:this|it|the (?:draft|announcement|article|blog post))\s+for\s+(?:x|twitter)\b)
  - match((?i)(?:^|\b(?:draft|write|compose|rewrite|revise|edit|prepare|create|review|plan|adapt|make|into)\s+)(?:(?:an?|the|my|our|me|us|this|some|new|short|launch)\s+){0,3}tweets?\b)
---

## Overview

Draft an X post, reply, quote or connected thread. If the input is a report, pull out the observation the reader can use here; don't serialize the article.

## Mental model

A reply has a parent; a single may be seen without context; a thread connects posts from one author (X Help, How to create a thread on X). Decide which context the reader will actually have.

## Rules

- A complete observation can stand alone. In an ordinary post the budget is 280 weighted characters, not a raw string length. Check final handles, emoji and links against the composer (X Developer Docs, Counting Characters). Narrow the point before sacrificing its qualification.
- Use a thread when successive posts add distinct evidence. Give the root enough context to stand alone. Reply if answering a speaker; quote when sharing the original with readers who need added context. These are house uses of X's conversation formats, not reach tactics.
- For screenshot evidence, summarize the relevant image text and describe the change, not the decorative chrome (X Help, How to write great image descriptions). Put the working destination in the post if readers need it to inspect the claim; don't hide it in a reply on the theory that all links are penalized.
- X's Authenticity policy prohibits manipulative activity. The Paid Partnerships Policy requires the Paid Partnership disclosure for qualifying organic third-party promotions, including gifts or commissions. Check product and regional restrictions before proposing a partnership post.

### Evidence, voice and access

- Name the reader's task in words they use. Keep necessary technical terms; cut jargon that serves only to impress (US federal plain language guidance, “Avoid jargon”). House voice practice: use approved samples rather than a generic platform persona. Don't invent experience, credentials, slang or mistakes.
- Check what the words and images together imply. Keep the test conditions with the result. Narrow claims that the source cannot support (US FTC, Advertising FAQs for Small Business, on implied claims and substantiation). A before/after comparison can't rule out another cause (UK digital health evaluation guidance, Before-and-after study: comparative studies).
- For endorsements affecting US consumers, put any material connection with the endorsement, not behind “more” or only on the profile. In video, disclose in the video itself; a native label alone may not suffice. Never give someone a testimonial for a product they haven't tried (FTC, Disclosures 101 for Social Media Influencers). Check the intended market separately.
- Describe meaningful visual evidence in context, caption speech and meaningful sounds, and narrate or describe visual-only information (W3C WAI, Informative Images and Making Audio and Video Media Accessible). House clearance: confirm permission for the actual quote, recording and intended reuse; redact private details.

### Launch and follow-up

House planning, adapted from the UK Government Digital Service Social media playbook, “Community management”, “Creating an editorial calendar” and “Measure and evaluate your performance”: record audience, available proof, speaker, requested action or deliberate no-action, and who can answer. Use a preview when there is something to inspect, an announcement when access opens and a follow-up when an actual question or new result warrants it. Skip empty slots. No release calendar or first-hour reply target guarantees reach.

Keep native observations separate from downstream outcomes. Report a view as a view, a request as a request, and a verified booking or activation separately. For tagged destinations, Google Analytics Help, “URL builders”, distinguishes campaign source, medium, campaign name and creative variant. Missing attribution stays unknown.

## Examples

These are fictional teaching briefs and drafts, not reported results. Their premises are illustrative; production copy needs equivalent supplied evidence. Bracketed specifics remain unpublishable until filled and verified.

### Developer tool: artifact post

Illustrative brief: dry technical voice; patch preview works; generated files are excluded.

> The patch preview shows which files the rename will touch before you accept it. Generated files are excluded for now. The recording follows the change through review.

Why it works: the artifact rule makes the demo's inspection task clear.
The provenance rule keeps the supported limitation beside the claim.

### B2B SaaS: customer proof

Example brief: approved customer measurement still needs to be supplied.

> [Customer] reduced invoice review time from [before] to [after] during [period]. This covered [cohort]; disputed invoices still needed manual review. Method and approved results: [source URL].

Why it works: the proof shape includes measurement scope and an unresolved condition.
The provenance rule makes the missing evidence visible; this draft cannot ship yet.

### Consumer creator: product availability

Illustrative brief: ceramicist's warm, plain voice; sample photos show darker glaze around the handle; glaze varies. No personal preference has been supplied.

> The blue glaze runs darker around the handle, as the sample photos show. Each fired piece will vary. Available pieces: [shop URL].

Why it works: the description uses supplied visual facts without inventing the maker's preference.
The link rule puts the shopping path beside the product's real limitation.

### Local service: reply in a casual chain

Illustrative brief: bicycle mechanic's conversational voice; someone asks whether a chain noise can be diagnosed from a clip.

Weak draft problem: it offers a confident diagnosis without seeing the bicycle.

> That noise could be the chain rubbing the front derailleur. I can't confirm it from the clip, so a side view while you turn the pedals would help.

Why it works: chain matching keeps the reply conversational and useful.
The evidence rule preserves uncertainty without adding fake mobile typing errors.

## Checklist

- [ ] Copy answers the reader's question in this format; the asset shows what the words claim.
- [ ] Each specific has a source; the author owns any first-person claim. No unresolved example field is publishable.
- [ ] Required disclosure, permissions and accessible alternatives travel with the post.
- [ ] Account, destination, format and visible controls checked or marked unverified.
- [ ] Copy and asset notes are separate. Include reply coverage and outcome measures when relevant. A draft does not authorize publication, scheduling, paid amplification or outreach.

## Composition / References

For composer, policy and automation checks use reference/mechanics.md; for launch and attribution use reference/launch.md; for alternative drafts see reference/examples.md.
