---
name: social-medium
title: "Medium Publishing Playbook"
description: "Draft and revise Medium stories in the author's voice: publication submissions, canonical syndication, disclosure, metrics. Use when writing for Medium."
license: Apache-2.0
compatibility: "Requires a text editor; network access and a Medium account for publishing and story statistics."
rules:
  - match((?i)\bmedium\.com\b)
  - match((?i)\bmedium\s+(article|post|story|publication|draft|piece|newsletter)\b)
  - match((?i)\b(post|write|writing|publish|publishing|draft)\s+(on|to|for)\s+medium\b)
  - match((?i)\bmedium\s+partner\s+program\b)
  - match((?i)\bboost\s+nomination\b)
---

## Overview

Choose a Medium story when the reader needs a developed argument, a firsthand account or a reproducible walkthrough. A reported guide or comparison needs source-backed claims, purpose-built structure and verified visuals in addition to Medium's own rules. A brief essay can be complete; a feed introduction is a separate short draft. A request for a short social announcement is not permission to expand it into a generic blog post.

## Rules and publishing decisions

- Separate permission to publish from eligibility for wider distribution or the paywall. Medium distinguishes Network, General and Boost; human curators evaluate Boost and no layout guarantees it. Its guidance asks for an earned claim, reader value and a title/subtitle that accurately present the story. A cover is not required for Boost. Source: Medium Help Center, Medium’s Distribution Guidelines: How curators review stories for Boost, General, and Network Distribution, article 360006362473.
- Review actual authorship. Disclose incorporated AI-generated prose within the first two paragraphs; identify generated imagery in its caption. Outlining, spelling/grammar checks and fact verification alone do not need disclosure. Predominantly generated writing with little human change cannot go behind the Partner Program paywall; AI-generated content is ineligible for General distribution. Disclosure does not make it Boost-eligible. Sources: Medium Help Center, Artificial Intelligence (AI) content policy, article 22576852947223; Medium Help Center, Medium’s Distribution Guidelines: How curators review stories for Boost, General, and Network Distribution, article 360006362473.
- Choose a native story, a submission or syndication deliberately. The publication's own submission guidelines and live acceptance controls determine eligibility; submission is not acceptance. Only import work the author may republish. Import on the web backdates the story and sets the source canonical. Add up to five relevant topics, not five filler tags. Sources: Medium Help Center, How to submit a story to a publication, article 213904978; Medium Help Center, Importing a post to Medium, article 214550207; Medium Help Center, Using topics, article 214741038.
- First-party promotion is allowed; third-party advertising and sponsorships are not, and affiliate links require disclosure. For a link to subscribe on the author's platform, place the required offsite notice immediately next to it. Obtain explicit consent from all parties before publishing private communications, even if names are redacted. Permission to include a link does not make a sales pitch eligible for broader distribution. Sources: Medium Help Center, Medium Rules, article 213477928; Medium Help Center, Medium’s Distribution Guidelines: How curators review stories for Boost, General, and Network Distribution, article 360006362473.
- For paywall sharing, editor handoff and performance interpretation, use [reference/mechanics.md](reference/mechanics.md). A Friend Link grants access to a paywalled story; it doesn't remove the paywall for everyone. Source: Medium Help Center, About Friend Links, article 360006543813.

## House method: shape and voice

Decide what the reader can judge by the end. For a tutorial, give a copyable test and its limits; for a founder essay, show the actual decision and cost; for a case study, retain the baseline, measurement period, exclusions and any simultaneous change. Start with the evidence or question that makes this story worth reading. Don't require an anecdote, image, sales link or fixed length. Preserve distinctive author language that the record supports. Use descriptive subheads or a visual with a text equivalent when it helps explain the method. These are editorial ways to serve the reader, not Boost criteria. Sources: Medium Help Center, Medium’s Distribution Guidelines: How curators review stories for Boost, General, and Network Distribution, article 360006362473; Associated Press, Telling the Story, sections on quotations, corrections and fabrications; W3C WAI, Writing for Web Accessibility, tips on headings, links, text alternatives, transcripts and captions.

## Examples

House illustrations, not reported customer outcomes. Replace bracketed fields from author records. Proof stories still have to pass the promotion and disclosure gates.

Disclosure example, only if true: “An AI writing tool helped draft the explanation. I checked it against the attached records.” Describe the actual contribution; this wording cannot make generated writing paywall-eligible.

### Developer tool: opening and demo

Illustrative brief: maintainer, reproducible parser failure, workaround still required.

Bad opening: “It's not about parsing. It's about trust. Here's the thing.”

Better title: “Where our parser loses quoted commas”

> The attached fixture puts a comma inside a quoted field. Our parser splits it anyway. I maintain the parser; this walkthrough follows that failure into the tokenizer and shows the workaround we can support today. Multiline fields remain outside this test.

Package: readable fixture and output; link the reproduction beside the explanation.

Why it works: the opening earns its claim through the artifact rule.
Why it works: the limitation prevents a miracle-fix story.

### B2B SaaS: bounded customer proof

Bad: “Our approval tool transformed the customer's entire operation.”

Better title: “The approval queue after the routing change”

> At [customer], median approval time moved from [before] to [after] during [window], across [denominator] requests. The team also changed staffing. I work for [vendor], and the attached case notes can't isolate the software's contribution.

Package: permission and measurement method; end with a relevant evaluation link, not a purchase demand.

Why it works: the proof shape preserves the denominator and attribution limit.
Why it works: placeholders enforce provenance; this draft isn't publishable yet.

### Consumer creator: objection and artifact

Illustrative brief: sewing-pattern designer; prototype permits a seated reach test; durability untested.

Bad: “The perfect pocket for every commuter.”

Better opening:

> I moved the pocket opening toward the side seam so I could reach it while seated. The prototype photo shows the resulting fold. I sell the pattern; this version still needs wear testing before I recommend it for heavy fabric.

Package: credited prototype photo with alt text; offer the pattern's measurement sheet after explaining the test.

Why it works: the objection answer shows the artifact before the CTA.
Why it works: the author owns the commercial relationship and remaining uncertainty.

### Local service: decision and follow-up

Illustrative brief: repair shop owner; intake photos support estimates; hidden damage remains unknown.

Bad: “A simple change fixed our quoting problem forever.”

Better title: “Why we ask for a hinge photo before quoting a repair”

> A close photo lets me see whether the hinge plate has pulled away from the frame. I can then explain the likely repair before the visit. I still can't see concealed rot, so the estimate stays provisional until we inspect the door.

Package: permission-cleared example photo and caption; link booking after the limits. Follow up with actual inspection findings when available.

Why it works: the founder decision explains a buyer-facing constraint.
Why it works: the service claim stays bounded instead of inventing a success statistic.

## Checklist

Apply the authorship, rights, publication and access checks above. House handoff: preview headline, evidence, captions, links and actual access path; identify any evidence or permission still missing. Leave posting separate from the draft.
