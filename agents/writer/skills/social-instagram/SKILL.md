---
name: social-instagram
title: "Instagram Publishing Playbook"
description: "Write and revise Instagram captions, Reels, carousels and Stories in the author's voice, with a publishing package. Use when drafting for Instagram."
license: Apache-2.0
compatibility: "Network access for current platform checks; Instagram account access for composer previews and account-level Insights."
rules:
  - match((?i)(?:^|\b(?:draft|write|compose|rewrite|revise|edit|prepare|create|review|plan|adapt|make|into)\s+)(?:(?:an?|the|my|our|me|us|this|some|new|short|launch)\s+){0,3}(?:instagram|ig|insta)\s+(?:post|caption|reel|carousel|story|stories|launch|bio|replies)s?\b)
  - match((?i)(?:^|\b(?:draft|write|compose|rewrite|revise|edit|prepare|create|review|plan|adapt|make|into)\s+)(?:(?:an?|the|my|our|me|us|this|some|new|short|launch)\s+){0,3}(?:post|caption|reel|carousel|story|stories|launch|bio|replies)s?\s+(?:on|to|for|in)\s+(?:instagram|ig|insta)\b)
  - match((?i)\b(?:adapt|rewrite|repurpose)\s+(?:this|it|the (?:draft|announcement|article|blog post))\s+for\s+(?:instagram|ig|insta)\b)
---

## Overview

Draft the caption, Reel beats, carousel frames or Story. Translate the evidence into that surface rather than pasting an article into the caption.

## Mental model

Meta's New Ways to Create Content on Instagram distinguishes photos, carousels, Reels and Stories. Assign evidence to a format that can carry it: motion for a process, stills for detail, a sequence for comparison. Those are editorial choices, not a ranking of formats.

## Rules

- Reel: open on the viewer's task or story tension. Show the action and observable result with the relevant conditions, or land the story turn. For a review, say who it suits and show a tradeoff. Keep the usable takeaway in the Reel and state any material caveat beside the claim in both the Reel and the post caption; choose a cover that identifies the subject when cropped. Instagram’s “How to make Instagram Reels: the complete 2026 guide” (September 2026) distinguishes timed speech captions from text overlays: correct the captions, use overlays to label evidence, and preview both at phone size with sound off.
- Carousel: keep comparison conditions readable on the frame that makes the claim. For a single photo, use the caption for context the image cannot show. Preview with the actual overlays.
- Story: for an availability notice or follow-up, give the viewer a usable next step. Test any proposed link sticker, profile link or reply route on the publishing account; don't assume a caption destination is tappable. Deliver a requested resource without treating the request as permission for further outreach.
- Put the disclosure on the sponsored Story frame or in the Reel itself (FTC, Disclosures 101). Instagram Help, About branded content on Instagram, requires tagging the business partner for branded content exchanged for value, including gifts. Don't report an invitation as accepted. Clear the media and sound for the intended use.
- A Trial Reel can be shown to non-followers first (Meta, Test Content With Non-Followers Using Trial Reels). Inspect the metrics available; don't promise that followers will react the same way or that every account can run a trial.

### Evidence, voice and access

- Name the reader's task in words they use. Keep necessary technical terms; cut jargon that serves only to impress (US federal plain language guidance, “Avoid jargon”). House voice practice: use approved samples rather than a generic platform persona. Don't invent experience, credentials, slang or mistakes.
- Check what the words and images together imply. Keep the test conditions with the result. Narrow claims that the source cannot support (US FTC, Advertising FAQs for Small Business, on implied claims and substantiation). A before/after comparison can't rule out another cause (UK digital health evaluation guidance, Before-and-after study: comparative studies).
- For endorsements affecting US consumers, put any material connection with the endorsement, not behind “more” or only on the profile. In video, disclose in the video itself; a native label alone may not suffice. Never give someone a testimonial for a product they haven't tried (FTC, Disclosures 101 for Social Media Influencers). Check the intended market separately.
- Describe meaningful visual evidence in context, caption speech and meaningful sounds, and narrate or describe visual-only information (W3C WAI, Informative Images and Making Audio and Video Media Accessible). House clearance: confirm permission for the actual quote, recording and intended reuse; redact private details.

### Launch and follow-up

House planning, adapted from the UK Government Digital Service Social media playbook, “Community management”, “Creating an editorial calendar” and “Measure and evaluate your performance”: record audience, available proof, speaker, requested action or deliberate no-action, and who can answer. Use a preview when there is something to inspect, an announcement when access opens and a follow-up when an actual question or new result warrants it. Skip empty slots. No release calendar or first-hour reply target guarantees reach.

Keep native observations separate from downstream outcomes. Report a view as a view, a request as a request, and a verified booking or activation separately. For tagged destinations, Google Analytics Help, “URL builders”, distinguishes campaign source, medium, campaign name and creative variant. Missing attribution stays unknown.

## Examples

All examples are illustrative drafting scenarios. Bracketed facts and access paths require supplied evidence and verification before publication. Directions, quoted outcomes, and first-person claims are not real customer evidence.

### Developer tool: demo Reel

Scenario: a maintainer supplies a recording and confirms the supported boundary.

| Beat | Visual / on-screen copy | Voiceover |
|---|---|---|
| Hook | Actual stale-file result: “Find the caller of [symbol]” | “I'm tracing [symbol] after this rename.” |
| Action | Show the query and result opening | “Here's the match in [file]. Opening it takes me to the call site.” |
| Limitation | Show the unsupported case | “Generated files still need [manual step].” |
| Last frame | “Try it on your repository” plus verified access path | “The setup guide is linked in my bio.” |

Caption: “In this recording, [tool/version] follows [symbol] through a rename in [repository]. Generated files still need [manual step]; the setup guide in my bio covers that boundary.”
Cover: “Trace a renamed symbol.” Supply accurate subtitles and a description of the demonstrated result.

Why it works: the format rule puts an observable task before the product pitch.
The provenance rule keeps compatibility and unresolved work visible.

### B2B SaaS: proof carousel

Opening slide: “[Customer]'s approval queue before the routing change.”
Following slide: “[Customer], [same queue scope and counting rule]: requests waiting for an owner, [before] during [baseline date/window] to [after] during [comparable comparison date/window]. [Other process change] also happened; this comparison can't isolate the software's effect. Source: [dated export identifier].”
Evidence slide: “[Dated export identifier]: [measurement method, comparable windows, and concurrent-change details].”
Keep the source identifier and conditions readable on the numerical frame. If they won't fit legibly, narrow the numerical claim; don't move its conditions to another frame.
Boundary slide: “Legal exceptions still need [manual review].”
Final slide: “The routing worksheet is available through the bio link.”

Caption: “[Customer] shared these approval logs with permission. The queue changed after [intervention], alongside [other change]. We can't isolate the software's effect from this comparison. The worksheet shows the routing rules.”
Asset brief: crop the approved export without hiding labels; redact private data. Alt text explains the comparison and conditions.

Why it works: independent opening frames follow the carousel rule.
The proof rule separates an observed change from a causal claim.

### Consumer maker: product photograph

Weak: “Meet the perfect mug for everyone.”
Revision: “The handle on [mug] leaves room for [demonstrated grip]. I photographed it beside [known-size object] so you can judge the scale. It hasn't been tested for [use]. Dimensions and current stock are linked in bio.”

Asset brief: photograph the actual mug in hand, without a generated product substitute. Alt text: “[Colour] mug held by its handle beside [object], showing [visible feature].” Follow-up Story: demonstrate the grip and answer material-care questions from supplied instructions.

Why it works: the single-image rule lets the physical evidence carry the post.
The caption rule replaces a universal promise with a visible detail and boundary.

### Local service: objection Stories and requested DM

Opening frame, actual work photo: “Assessing this sofa fabric for on-site cleaning.”
Following frame: “We need the care label and a patch check before quoting.”
Final frame: “Reply ‘fabric’ for the photo checklist. A photo alone can't confirm treatment safety.”

Accompanying caption: “Send the care-label photo privately; leave your address out of public replies. The checklist explains what we need before a booking.”
Requested DM: “Here's the checklist: [verified link]. If you'd like an assessment, may we ask about the fabric and stain?”
Asset brief: use a consented job photo with no identifying details; caption speech and describe the visible fabric.

Why it works: the CTA rule delivers a named resource before further qualification.
The voice rule answers a buying concern without inventing a successful treatment.

## Checklist

- [ ] Copy answers the reader's question in this format; the asset shows what the words claim.
- [ ] Each specific has a source; the author owns any first-person claim. No unresolved example field is publishable.
- [ ] Required disclosure, permissions and accessible alternatives travel with the post.
- [ ] Account, destination, format and visible controls checked or marked unverified.
- [ ] Copy and asset notes are separate. Include reply coverage and outcome measures when relevant. A draft does not authorize publication, scheduling, paid amplification or outreach.

## Composition / References

For Reel insights, labels and API handoff use reference/mechanics.md; for the launch, Story and requested-message package use reference/launch.md.
