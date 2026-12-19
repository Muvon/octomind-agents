---
name: social-bluesky
title: "Bluesky Publishing Playbook"
description: "Write and revise Bluesky posts, replies, threads and launch posts in the author's voice with sourced claims. Use when drafting for Bluesky."
license: Apache-2.0
compatibility: "Bluesky app or browser access for composer checks; network access for source and destination verification."
rules:
  - match((?i)(?:^|\b(?:draft|write|compose|rewrite|revise|edit|prepare|create|review|plan|adapt|make|into)\s+)(?:(?:an?|the|my|our|me|us|this|some|new|short|launch)\s+){0,3}(?:bluesky|bsky)\s+(?:post|reply|thread|quote|starter pack|launch|bio|replies)s?\b)
  - match((?i)(?:^|\b(?:draft|write|compose|rewrite|revise|edit|prepare|create|review|plan|adapt|make|into)\s+)(?:(?:an?|the|my|our|me|us|this|some|new|short|launch)\s+){0,3}(?:post|reply|thread|quote|starter pack|launch|bio|replies)s?\s+(?:on|to|for|in)\s+(?:bluesky|bsky)\b)
  - match((?i)\b(?:adapt|rewrite|repurpose)\s+(?:this|it|the (?:draft|announcement|article|blog post))\s+for\s+(?:bluesky|bsky)\b)
---

## Overview

Draft a Bluesky post, reply, quote or thread that makes sense in its conversation. Use a long source as supporting evidence, not as a section outline for posts.

## Mental model

People can choose custom feeds; a starter pack recommends accounts and feeds (Bluesky User FAQ, Custom Feeds; Introducing Bluesky Starter Packs). Neither tells you which readers saw a post. Check a specific feed's remit before pitching it as a home for a topic.

## Rules

- A standalone post carries an observation. A reply addresses the parent; a quote adds missing context for your own readers. Use a thread for connected observations; keep the condition on the post that needs it. House uses of the reply, quote and external-embed structures in Bluesky's Posts in-depth.
- The canonical app.bsky.feed.post lexicon caps text at 300 grapheme clusters. Preview each composed post including final handles, links and emoji. Don't replace the evidence with a teaser to make room. Attach an informative image description; check link-card title and destination when the reader needs the source.
- For a community launch, inspect the named feed and its description. Suggest a starter pack only if it will help readers find relevant people or feeds. Don't promise inclusion, followers or reposts.
- Identify the commercial nature of sponsored or promotional posts. Don't republish unauthorized private messages, spam replies or manipulate social signals (Bluesky Community Guidelines, privacy and platform integrity). Confirm the intended interaction controls before promising an open Q&A.

### Evidence, voice and access

- Name the reader's task in words they use. Keep necessary technical terms; cut jargon that serves only to impress (US federal plain language guidance, “Avoid jargon”). House voice practice: use approved samples rather than a generic platform persona. Don't invent experience, credentials, slang or mistakes.
- Check what the words and images together imply. Keep the test conditions with the result. Narrow claims that the source cannot support (US FTC, Advertising FAQs for Small Business, on implied claims and substantiation). A before/after comparison can't rule out another cause (UK digital health evaluation guidance, Before-and-after study: comparative studies).
- For endorsements affecting US consumers, put any material connection with the endorsement, not behind “more” or only on the profile. In video, disclose in the video itself; a native label alone may not suffice. Never give someone a testimonial for a product they haven't tried (FTC, Disclosures 101 for Social Media Influencers). Check the intended market separately.
- Describe meaningful visual evidence in context, caption speech and meaningful sounds, and narrate or describe visual-only information (W3C WAI, Informative Images and Making Audio and Video Media Accessible). House clearance: confirm permission for the actual quote, recording and intended reuse; redact private details.

### Launch and follow-up

House planning, adapted from the UK Government Digital Service Social media playbook, “Community management”, “Creating an editorial calendar” and “Measure and evaluate your performance”: record audience, available proof, speaker, requested action or deliberate no-action, and who can answer. Use a preview when there is something to inspect, an announcement when access opens and a follow-up when an actual question or new result warrants it. Skip empty slots. No release calendar or first-hour reply target guarantees reach.

Keep native observations separate from downstream outcomes. Report a view as a view, a request as a request, and a verified booking or activation separately. For tagged destinations, Google Analytics Help, “URL builders”, distinguishes campaign source, medium, campaign name and creative variant. Missing attribution stays unknown.

## Examples

These are illustrative briefs and drafts, not reports of real releases. Product behavior is stipulated only for teaching. Replace bracketed fields with supplied evidence before publishing; unfilled examples aren't publishable.

### Developer tool: artifact launch

Illustrative brief: the author built a config comparison tool; it doesn't inspect environment variables. Avoid the unsupported rewrite "The fastest config debugger."

> I built [tool] to show which config value wins when files overlap. The screenshot traces [setting] back to its source. Environment variables aren't covered yet. Try it on a sample config: [link]

Why it works: the launch rule puts a demonstrable function ahead of the pitch.
The limitation bounds the claim; the screenshot must come from the supplied build.

### B2B SaaS: customer proof

Illustrative brief: a customer approved a timed export comparison; manual review continued.

> With [customer]'s permission: their export took [before] before [change] and [after] afterward, on the same [dataset], measured over [measurement window]. They still review exceptions by hand. The comparison and its limits: [link]

Why it works: the proof rule keeps comparison conditions beside the outcome.
Every measurement needs a source; the unresolved manual step prevents a miracle-fix story.

### Creator: print announcement

Illustrative brief: a printmaker photographed a finished print; no digital edition exists.

> The print of [title] is ready. I've included a close-up of the paper because the texture disappears in the flat scan. This is a physical print; there's no download edition. Sizes and shipping details: [link]

Why it works: the image rule gives the photograph a specific job.
The creator's practical register and format limitation serve an actual purchase decision.

### Local service: answer an expressed need

Illustrative brief: someone asked whether a repair shop accepts walk-ins; the shop requires bookings.

> I run [shop]. We can assess that seam, but please book before bringing the jacket in. A photo of the lining will help us check whether we can reach the damage. Booking details: [link]

Why it works: the reply rule answers the existing question and makes affiliation clear.
The shop offers an assessment without promising a repair outcome.

### Quote: add a useful boundary

Illustrative brief: a museum posts its collection online; the supplied rights page limits commercial use. Quote the announcement with this added context:

> The [museum] collection is useful for studying [subject]. Check the rights notice on the individual image before putting it on merchandise; the collection's online availability doesn't establish permission for that use. Rights page: [link]

Why it works: the quote rule adds a concrete distinction for the author's readers.
The rights claim needs the supplied policy; don't generalize it to other collections.

### Thread: preserve context in each installment

Illustrative brief: a potter documented a glaze comparison and has no food-safety result. Draft the following as connected posts, previewing any automatic numbering.

> I kept [glaze] for the outside of [piece]. The photo shows how it pooled around the handle in [firing conditions]. I haven't established whether this glaze is suitable for food contact.

> For anyone comparing [glaze] with their own samples: this test used [clay body] and [firing conditions]. The darker patch is beside the handle. The flat test tile didn't show that pooling.

Why it works: the thread rule gives each installment its own subject and conditions.
The limited test supports an observation about appearance, with no safety promise.

## Checklist

- [ ] Copy answers the reader's question in this format; the asset shows what the words claim.
- [ ] Each specific has a source; the author owns any first-person claim. No unresolved example field is publishable.
- [ ] Required disclosure, permissions and accessible alternatives travel with the post.
- [ ] Account, destination, format and visible controls checked or marked unverified.
- [ ] Copy and asset notes are separate. Include reply coverage and outcome measures when relevant. A draft does not authorize publication, scheduling, paid amplification or outreach.

## Composition / References

For media, reply and tool constraints use reference/platform-mechanics.md; for interpreting launch observations use reference/measured-signals.md.
