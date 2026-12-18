---
name: social-tiktok
title: "TikTok Publishing Playbook"
description: "Draft TikTok scripts, captions and publishing packages in the author's voice for demos, launches and proof. Use when writing for TikTok."
license: Apache-2.0
compatibility: "Text and media editing; browser and TikTok account access for current publishing controls."
rules:
  - match((?i)(?:^|\b(?:draft|write|compose|rewrite|revise|edit|prepare|create|review|plan|adapt|make|into)\s+)(?:(?:an?|the|my|our|me|us|this|some|new|short|launch)\s+){0,3}tik\s?tok\s+(?:post|script|video|caption|launch|duet|stitch|reply|replies)s?\b)
  - match((?i)(?:^|\b(?:draft|write|compose|rewrite|revise|edit|prepare|create|review|plan|adapt|make|into)\s+)(?:(?:an?|the|my|our|me|us|this|some|new|short|launch)\s+){0,3}(?:post|script|video|caption|launch|duet|stitch|reply|replies)s?\s+(?:on|to|for|in)\s+tik\s?tok\b)
  - match((?i)\b(?:adapt|rewrite|repurpose)\s+(?:this|it|the (?:draft|announcement|article|blog post))\s+for\s+tik\s?tok\b)
---

## Overview

Write a TikTok that can be filmed or assembled: the first frame, spoken lines, demonstrated action, overlay and caption. A source article supplies evidence; it is not the script.

## Mental model

TikTok for Business's Creative Best Practices for TikTok Ads uses a hook, body and close. Borrow that structure when it helps the viewer follow a demonstration; ad guidance doesn't set organic thresholds. TikTok Newsroom’s “TikTok Next 2026: Our Trend Forecast for the Year Ahead” (January 2026) emphasized real stories and process: use it as a creative hypothesis, not policy. TikTok for Business’s TikTok Next trend report page rolls forward to the latest forecast.

## Rules

- Start from a real viewer question; Creator Search Insights surfaces searched topics and content gaps where available, not guarantees of demand or reach (TikTok Newsroom, “Get inspired with Creator Search Insights,” March 2024). Pair the opener with the actual fault or result; show the input, action, output and any condition that changes its meaning. For a review, show who it suits and an observed tradeoff. Leave a usable answer or decision in the clip; keep the same scope in the caption instead of asking for engagement to unlock the answer.
- Separate spoken lines, overlay, caption, sound cue and optional next step. Preview text clear of the interface and read the line aloud. Correct subtitles and supply photo descriptions where available (TikTok Newsroom, Building an Accessible and Inclusive TikTok; W3C WAI media guidance).
- Name what viewers can see. Use a relevant tag to identify the subject, not to promise search placement. TikTok's How TikTok recommends videos #ForYou describes personalized interactions and video information, not a fixed test audience or recipe.
- TikTok Business Help, How to turn on the Commercial Content Disclosure setting in TikTok: for promotion turn on disclosure and select Your brand or Branded content as applicable. TikTok's Commercial use of music on TikTok recommends the Commercial Music Library for promotion because general music licenses do not cover commercial use. Integrity and Authenticity requires labeling realistic AI-generated or significantly edited scenes or people and prohibits harmful or misleading uses even with a label.

### Evidence, voice and access

- Name the reader's task in words they use. Keep necessary technical terms; cut jargon that serves only to impress (US federal plain language guidance, “Avoid jargon”). House voice practice: use approved samples rather than a generic platform persona. Don't invent experience, credentials, slang or mistakes.
- Check what the words and images together imply. Keep the test conditions with the result. Narrow claims that the source cannot support (US FTC, Advertising FAQs for Small Business, on implied claims and substantiation). A before/after comparison can't rule out another cause (UK digital health evaluation guidance, Before-and-after study: comparative studies).
- For endorsements affecting US consumers, put any material connection with the endorsement, not behind “more” or only on the profile. In video, disclose in the video itself; a native label alone may not suffice. Never give someone a testimonial for a product they haven't tried (FTC, Disclosures 101 for Social Media Influencers). Check the intended market separately.
- Describe meaningful visual evidence in context, caption speech and meaningful sounds, and narrate or describe visual-only information (W3C WAI, Informative Images and Making Audio and Video Media Accessible). House clearance: confirm permission for the actual quote, recording and intended reuse; redact private details.

### Launch and follow-up

House planning, adapted from the UK Government Digital Service Social media playbook, “Community management”, “Creating an editorial calendar” and “Measure and evaluate your performance”: record audience, available proof, speaker, requested action or deliberate no-action, and who can answer. Use a preview when there is something to inspect, an announcement when access opens and a follow-up when an actual question or new result warrants it. Skip empty slots. No release calendar or first-hour reply target guarantees reach.

Keep native observations separate from downstream outcomes. Report a view as a view, a request as a request, and a verified booking or activation separately. For tagged destinations, Google Analytics Help, “URL builders”, distinguishes campaign source, medium, campaign name and creative variant. Missing attribution stays unknown.

## Examples

Fictional drafting scenarios (directional), not customer claims. Verify every depicted action before use; bracketed values need supplied evidence, and an unfilled example is not publishable.

### Developer tool: visible fault

Hook/script: “The retry duplicated this job. Watch the job ID when I replay the request. With deduplication enabled, the second request returns the existing job. This recording covers a replay after completion; a simultaneous retry still needs its own test.”

First-frame/overlay: show the duplicate rows; “Job retry demo.” Caption: “Job deduplication on a completed request. Concurrent retries aren't covered here. #BackendDevelopment”

Sound: recorded explanation, no music. Closer: “The runnable example is linked in the profile,” only after verifying that path. Cover: the duplicate rows with private data masked. Follow-up: answer concurrency questions without claiming an unrun test passed.

Why it works: the visible-fault hook names what the recording proves; the limitation bounds the access CTA.

### B2B SaaS: buyer question

Hook/script: “[Verified buyer question about assigning an unowned approval]? I assign the owner here, then the request appears in their queue. The routing works in this sandbox; nobody has measured response time from this demo.” Use a real question, quoted with permission or clearly paraphrased.

First-frame/overlay: show the unassigned request; “Approval routing demo.” Caption: “Approval routing with an assigned owner. Sandbox data; this doesn't establish faster decisions. #Procurement”

Sound: own narration. Closer: “The setup guide is linked in our profile,” after verifying that path. Cover: the owner field. Follow-up: explain permissions and distinguish routing from adoption.

Why it works: the buyer-question opening answers a documented concern visibly; the caption keeps a product action from becoming an invented business outcome.

### Consumer product: founder decision and artifact

Hook/script: “I kept [documented pocket design] in this prototype because [supplied founder rationale]. Here's the tradeoff: the mug fits, but the lid rubs the zip. I'll close the bag with it upright so you can see the pressure here. The size guide has the internal dimensions.” Use first person only for the founder's own supplied decision.

First-frame/overlay: show the prototype and design record; “Pocket design tradeoff.” Caption: “Mug fit in the side pocket. Check your mug against the internal dimensions. #BagDetails”

Sound: own speech with the zip audible. Closer: “Check the size guide before ordering.” Point to the verified product destination. Cover: contact point. Follow-up: answer sizing questions using supplied dimensions. Disclose the seller relationship.

Why it works: the decision-led opening ties the founder's rationale to an inspectable artifact; the honest limitation avoids the miracle-fix pattern.

### Local service: observable result

Hook/script: “This joint stays still in the repair check. Here's the movement before repair and the same check afterward. The repair was [documented repair]; this is [inspection date], so it doesn't establish long-term durability.”

First-frame/overlay: show the repaired joint under the check; “Chair joint repair.” Caption: “Chair joint repair in [service area]. Result shown at inspection; other joints weren't part of this job. #FurnitureRepair”

Sound: workshop recording and explanation. End after the inspection limitation; no CTA is needed. Cover: the joint, with customer permission. Follow-up: request consent before moving identifiable job details into a private inquiry.

Why it works: before/after footage is anchored to the same check; placeholders enforce provenance and the bounded result avoids a durability promise.

## Checklist

- [ ] Copy answers the reader's question in this format; the asset shows what the words claim.
- [ ] Each specific has a source; the author owns any first-person claim. No unresolved example field is publishable.
- [ ] Required disclosure, permissions and accessible alternatives travel with the post.
- [ ] Account, destination, format and visible controls checked or marked unverified.
- [ ] Copy and asset notes are separate. Include reply coverage and outcome measures when relevant. A draft does not authorize publication, scheduling, paid amplification or outreach.

## Composition / References

Use reference/evidence.md for native versus API constraints and measurement; use reference/launch-detail.md for creator briefs and launch handoff.
