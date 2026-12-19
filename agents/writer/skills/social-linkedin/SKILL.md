---
name: social-linkedin
title: "LinkedIn Publishing Playbook"
description: "Write and revise LinkedIn posts, launch copy and comments in the author's voice, with customer-proof handling. Use when drafting for LinkedIn."
license: Apache-2.0
compatibility: "Browser and network access for source checks and LinkedIn previews."
rules:
  - match((?i)(?:^|\b(?:draft|write|compose|rewrite|revise|edit|prepare|create|review|plan|adapt|make|into)\s+)(?:(?:an?|the|my|our|me|us|this|some|new|short|launch)\s+){0,3}linkedin\s+(?:post|comment|repost|launch|(?:document |video )?caption|profile|replies)s?\b)
  - match((?i)(?:^|\b(?:draft|write|compose|rewrite|revise|edit|prepare|create|review|plan|adapt|make|into)\s+)(?:(?:an?|the|my|our|me|us|this|some|new|short|launch)\s+){0,3}(?:post|comment|repost|launch|(?:document |video )?caption|profile|replies)s?\s+(?:on|to|for|in)\s+linkedin\b)
  - match((?i)\b(?:adapt|rewrite|repurpose)\s+(?:this|it|the (?:draft|announcement|article|blog post))\s+for\s+linkedin\b)
---

## Overview

Draft a LinkedIn feed post, comment, document caption or launch update. Give a professional reader the decision or demonstration in the post itself. A full Article, newsletter issue or blog is a different deliverable.

## Mental model

LinkedIn's Professional Community Policies ask for professional, trustworthy contributions. Prefer a real decision, test or question to a performance of expertise. Readers should know what the author did, what changed, and what is still uncertain.

## Rules

- Use a feed post for a decision, a comment for an answer to someone's argument, or a repost with commentary to credit and extend another person's work. State the professional consequence rather than announcing excitement. These are house format choices.
- For a procedure, consider a document with a descriptive cover and readable steps; for a state change, use a labeled comparison or captioned recording. Use a poll only for a real question; volunteers aren't a representative sample. LinkedIn Help, Post and share updates, documents media, documents, polls, audience and comment settings and a 3,000-character post limit, not a target.
- Choose the member for that person's decision and the Page for an organizational statement. LinkedIn's How LinkedIn Is Improving the Feed describes action against pods, automated comments and engagement bait. Don't script identical employee replies or move links into comments to chase promised reach.
- LinkedIn Help, Label post as brand partnership, requires the Brand Partnership label for a post in exchange for value. Check the post settings and make the relationship clear. Add alternative text to images for accessibility documents the image alt-text control; review it before handoff.

### Evidence, voice and access

- Name the reader's task in words they use. Keep necessary technical terms; cut jargon that serves only to impress (US federal plain language guidance, “Avoid jargon”). House voice practice: use approved samples rather than a generic platform persona. Don't invent experience, credentials, slang or mistakes.
- Check what the words and images together imply. Keep the test conditions with the result. Narrow claims that the source cannot support (US FTC, Advertising FAQs for Small Business, on implied claims and substantiation). A before/after comparison can't rule out another cause (UK digital health evaluation guidance, Before-and-after study: comparative studies).
- For endorsements affecting US consumers, put any material connection with the endorsement, not behind “more” or only on the profile. In video, disclose in the video itself; a native label alone may not suffice. Never give someone a testimonial for a product they haven't tried (FTC, Disclosures 101 for Social Media Influencers). Check the intended market separately.
- Describe meaningful visual evidence in context, caption speech and meaningful sounds, and narrate or describe visual-only information (W3C WAI, Informative Images and Making Audio and Video Media Accessible). House clearance: confirm permission for the actual quote, recording and intended reuse; redact private details.

### Launch and follow-up

House planning, adapted from the UK Government Digital Service Social media playbook, “Community management”, “Creating an editorial calendar” and “Measure and evaluate your performance”: record audience, available proof, speaker, requested action or deliberate no-action, and who can answer. Use a preview when there is something to inspect, an announcement when access opens and a follow-up when an actual question or new result warrants it. Skip empty slots. No release calendar or first-hour reply target guarantees reach.

Keep native observations separate from downstream outcomes. Report a view as a view, a request as a request, and a verified booking or activation separately. For tagged destinations, Google Analytics Help, “URL builders”, distinguishes campaign source, medium, campaign name and creative variant. Missing attribution stays unknown.

## Examples

These are fictional teaching scenarios with bounded outcomes, not customer evidence. Bracketed fields are provenance placeholders; affected drafts aren't publishable until filled and verified. Package notes stay outside the post.

### Developer tool: demo caption

> The migration preview flags an index rebuild before you apply the schema change.
>
> I'm showing it against a disposable database in this recording. It catches the rebuild in this example; it doesn't estimate the lock time on your production workload. The runnable example and setup notes are at [demo URL].

Package: native screen recording, corrected captions, readable command output.

Why it works: the demo shape gives the buyer an inspectable task.
It follows the provenance rule and names what the demonstration cannot establish.

### B2B SaaS: customer proof

> The review queue got shorter after [customer] changed how disputed invoices were assigned.
>
> In [source period], the median wait moved from [before] to [after] for [eligible invoices]. They also changed staffing, so we can't isolate our routing feature's contribution. [Approved case-study URL] includes the measurement method and the cases excluded.

Package: approved comparison image, alt text with conditions; disclose the supplier relationship.

Why it works: the customer-outcome shape retains denominator and confounder.
Every missing specific is marked; the copy avoids a miracle-fix claim.

### Consumer product maker: design decision

Illustrative source brief: the maker's test notes report corner wear before the pages were used up; the maker chose a replaceable cover despite extra hinge bulk, documented in a side-view photo.

> I kept the notebook cover replaceable after the pocket test.
>
> The corners wore before the pages were used up. A replaceable cover adds bulk at the hinge, which you can see in the side-view photo. I'm keeping that tradeoff in this version; it won't suit someone who wants the thinnest notebook.

Package: multi-image wear detail and side view, descriptive alt text. No CTA.

Why it works: register matching preserves a maker's direct explanation.
The decision has a visible cost and makes no durability promise beyond the test.

### Local services: availability notice

Weak, illustrative: “Delighted to announce our amazing new service.”

> We're opening evening repair appointments for people who can't leave a bike during work.
>
> The booking page lists jobs we can finish during the appointment. If inspection finds damage that needs parts, we'll agree a return visit before starting that work. Availability and the inspection fee are at [booking URL].

Package: booking link in the root post; staffed replies about eligible repairs.

Why it works: the launch shape makes availability useful without a fabricated lesson.
The service boundary replaces generic excitement and avoids promising every repair immediately.

## Checklist

- [ ] Copy answers the reader's question in this format; the asset shows what the words claim.
- [ ] Each specific has a source; the author owns any first-person claim. No unresolved example field is publishable.
- [ ] Required disclosure, permissions and accessible alternatives travel with the post.
- [ ] Account, destination, format and visible controls checked or marked unverified.
- [ ] Copy and asset notes are separate. Include reply coverage and outcome measures when relevant. A draft does not authorize publication, scheduling, paid amplification or outreach.

## Composition / References

For feed and composer checks use reference/mechanics.md; for partner, customer and follow-up copy use reference/launch.md.
