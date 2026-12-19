---
name: social-reddit
title: "Reddit Publishing Playbook"
description: "Draft Reddit posts, comments, AMAs and launches that follow subreddit rules, with disclosure and proof. Use when preparing content for a subreddit."
license: Apache-2.0
compatibility: "Requires network access to current Reddit rules and post pages; some research requires an authenticated session."
rules:
  - match((?i)(?:^|\b(?:draft|write|compose|rewrite|revise|edit|prepare|create|review|plan|adapt|make|into)\s+)(?:(?:an?|the|my|our|me|us|this|some|new|short|launch)\s+){0,3}(?:reddit|subreddit|r/[a-z0-9_]+)\s+(?:post|comment|reply|AMA|launch|title|replies)s?\b)
  - match((?i)(?:^|\b(?:draft|write|compose|rewrite|revise|edit|prepare|create|review|plan|adapt|make|into)\s+)(?:(?:an?|the|my|our|me|us|this|some|new|short|launch)\s+){0,3}(?:post|comment|reply|AMA|launch|title|replies)s?\s+(?:on|to|for|in)\s+(?:reddit|subreddit|r/[a-z0-9_]+)\b)
  - match((?i)\b(?:adapt|rewrite|repurpose)\s+(?:this|it|the (?:draft|announcement|article|blog post))\s+for\s+(?:reddit|subreddit|r/[a-z0-9_]+)\b)
  - match((?i)\b(?:reply|respond|comment)\s+(?:to|in|on)\s+(?:this\s+)?r/[a-z0-9_]+\b)
---

## Overview

Draft a post, comment or AMA for a particular subreddit. Begin with its community rules and the question people are discussing, not an article outline or promotional calendar.

## Mental model

Reddit Rules, rule 2, requires authentic participation and compliance with community rules. Reddit Help, How do I keep spam out of my community?, distinguishes promotion from spam and leaves promotion rules to each community. Disclosure doesn't override a local ban.

## Rules

- Inspect the current rules at `/r/<community>/about/rules`, pinned threads and composer notices. Record the local requirements for links, promotion, titles, flair, AI assistance and eligibility. If prohibited, stop; if unclear, prepare a moderator question rather than marking a draft cleared. Don't treat a posting ratio as a sitewide license.
- Read the parent and neighboring replies. Answer the actual speaker and distinguish their words from your inference. Use a new text post for a standalone question, a gallery for details people need to see, or a permitted showcase thread for relevant work. Use a descriptive title, disclose affiliation and supply a usable answer without requiring a click. House applications of Reddiquette, not universal title or length rules.
- For an AMA, confirm topic, guest, availability, moderator coverage and any required proof before drafting the headline, intro and invitation for questions. Reddit Help's AMA checklist for moderators calls for confirming the time, assets and proof photo if applicable. Don't promise everyone an answer or expose private identity documents.
- Don't coordinate votes, use alternate accounts for apparent support, evade a ban or mass-message commenters (Reddit Help, Disrupting Communities and Spam). Use the permitted moderation route or stop.

### Evidence, voice and access

- Name the reader's task in words they use. Keep necessary technical terms; cut jargon that serves only to impress (US federal plain language guidance, “Avoid jargon”). House voice practice: use approved samples rather than a generic platform persona. Don't invent experience, credentials, slang or mistakes.
- Check what the words and images together imply. Keep the test conditions with the result. Narrow claims that the source cannot support (US FTC, Advertising FAQs for Small Business, on implied claims and substantiation). A before/after comparison can't rule out another cause (UK digital health evaluation guidance, Before-and-after study: comparative studies).
- For endorsements affecting US consumers, put any material connection with the endorsement, not behind “more” or only on the profile. In video, disclose in the video itself; a native label alone may not suffice. Never give someone a testimonial for a product they haven't tried (FTC, Disclosures 101 for Social Media Influencers). Check the intended market separately.
- Describe meaningful visual evidence in context, caption speech and meaningful sounds, and narrate or describe visual-only information (W3C WAI, Informative Images and Making Audio and Video Media Accessible). House clearance: confirm permission for the actual quote, recording and intended reuse; redact private details.

### Launch and follow-up

House planning, adapted from the UK Government Digital Service Social media playbook, “Community management”, “Creating an editorial calendar” and “Measure and evaluate your performance”: record audience, available proof, speaker, requested action or deliberate no-action, and who can answer. Use a preview when there is something to inspect, an announcement when access opens and a follow-up when an actual question or new result warrants it. Skip empty slots. No release calendar or first-hour reply target guarantees reach.

Keep native observations separate from downstream outcomes. Report a view as a view, a request as a request, and a verified booking or activation separately. For tagged destinations, Google Analytics Help, “URL builders”, distinguishes campaign source, medium, campaign name and creative variant. Missing attribution stays unknown.

## Examples

These fictional briefs and drafts illustrate craft, not real testimonials or publishable claims. For actual work, use the author's evidence and disclosure appropriate to the production process.

### Developer tool: artifact post

Brief: a maintainer writes terse debugging notes; a saved trace shows a dry-run reporting error, and the fix is untested on remote storage.

> Title: Our dry-run report skipped filenames containing tabs
>
> I maintain the tool. The files were present in the scan, but our report parser dropped those rows. The attached trace shows the point where they disappeared. The patched report includes them on local storage; remote storage is still untested. Reproducer: [source link].

Why it works: ownership is visible, the artifact supports the claim, and the limitation follows the proof rule without an invented success story.

### B2B SaaS: objection reply

Brief: an operations founder writes plain, candid replies; the product's pilot still required manual weekend refunds.

> Keep your current refund workflow for now. I work on the product you're considering, and our pilot team still entered weekend refunds by hand. Your unattended-weekend requirement rules us out. The current limitation is documented at [source].

Why it works: it answers the buyer's situation without a pitch; the source and unsuitable case apply the community and reply guidance.

### Consumer maker: proof caption

Brief: a bag maker writes tactile descriptions; ride photos show a repaired seam and persistent strap rubbing.

> Title: The bag held at the seam, but the strap still rubs
>
> This is the bag I sew for my shop. You can see the pale scuff beside the buckle in the close-up. The repaired seam held during the loaded ride; the strap rubbing hasn't improved. I'm leaving that photo in the listing so buyers can see where it wears.

Why it works: the caption ties visible wear to documented use; the bounded outcome follows the proof rule, and no CTA is needed.

### Local service: experience post

Brief: a tailor writes practical job notes; the customer approved a pocket repair, kept the worn lining, and permitted the photos.

> Title: Keeping the worn lining during a pocket repair
>
> I run the alterations shop that did this repair. The pocket is usable again. The customer wanted to keep the lining, so the fraying you can see in the photo is still there; replacing it would be a separate job. Photos shared with permission.

Why it works: affiliation and job scope are explicit, and the remaining issue prevents a misleading before/after promise.

## Checklist

- [ ] Copy answers the reader's question in this format; the asset shows what the words claim.
- [ ] Each specific has a source; the author owns any first-person claim. No unresolved example field is publishable.
- [ ] Required disclosure, permissions and accessible alternatives travel with the post.
- [ ] Account, destination, format and visible controls checked or marked unverified.
- [ ] Copy and asset notes are separate. Include reply coverage and outcome measures when relevant. A draft does not authorize publication, scheduling, paid amplification or outreach.

## Composition / References

For venue checks, measurement and worked edits use reference/examples.md; for authorship questions and corrections see reference/ai-tells.md and reference/imperfections.md.
