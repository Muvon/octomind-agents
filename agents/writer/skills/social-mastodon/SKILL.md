---
name: social-mastodon
title: "Mastodon Publishing Playbook"
description: "Write and revise Mastodon posts, replies and launches in the author's voice, with accessibility and disclosure. Use when drafting for Mastodon."
license: Apache-2.0
compatibility: "Browser or HTTP access for current server rules, composer limits, and source verification."
rules:
  - content(mastodon)
  - content(fediverse)
  - content(activitypub)
  - content(toot)
  - match((?i)\bpost\s+(on|to|for)\s+mastodon\b)
  - match((?i)\bthe\s+fediverse\b)
---

## Overview

Write for the author’s server, intended audience and conversation. A release announcement, reply or photo caption is a post, not a miniature article. Use a durable guide only when the task needs it and the root post can still explain what the link offers.

## Rules

- Choose audience before drafting. Public posts are eligible for public feeds; Quiet public keeps a post out of live feeds, explore and search, not off the public web. Followers includes mentioned accounts. Private mention is for mentioned accounts, not an encrypted support channel. Check recipients before adding someone to a reply. Source: Mastodon documentation, Posting to your profile.
- Separate visibility from interaction permissions. Public and Quiet public posts can limit who may quote them; a follower-only post or private mention can only be quoted by its author. A hashtag can help readers discover a public post; it does not override privacy. Use a content warning to identify what is behind the fold and meet the actual server’s sensitive-media rules. Sources: Mastodon documentation, Posting to your profile; Mastodon documentation, Quoting other posts.
- Check local limits, media descriptions, polls and the client’s preview rather than assuming all servers implement common defaults. Do not shorten a link just to save characters when the server reserves a fixed length per URL. See [reference/mechanics.md](reference/mechanics.md). Sources: Mastodon documentation, Instance entity, configuration; Mastodon documentation, instance API methods; Mastodon documentation, Posting to your profile.
- Apply the rules of the account’s own server. On the two servers operated by Mastodon, disclose generative-AI content; accounts primarily or exclusively posting it are prohibited. Do not generalize those standards to every independent server. Sources: Mastodon, Community Standards for mastodon.social and mastodon.online; Mastodon, Announcing new Terms of Service for our servers.

## House method: voice, proof and participation

For a release, say what is available, who can try it and what it cannot do yet. For a demonstration, show the inspectable change and describe the meaningful detail in the attachment. A documented decision can be in the maintainer’s voice; a project account should not borrow an invented personal memory. Use a short answer for a specific reply and link a longer explanation if needed. Note a financial relationship rather than presenting a seller as an independent reviewer. These are handoff choices, not federation or ranking rules. Sources: Associated Press, Telling the Story, sections on quotations, corrections and fabrications; W3C WAI, Writing for Web Accessibility, tips on headings, links, text alternatives, transcripts and captions.

Choose topic tags that name the actual conversation; no tag quota. Send an update when there is new evidence or an unresolved question, not merely to keep a thread active. For a launch report, distinguish a boost, a reply and a verified trial; use [reference/evidence.md](reference/evidence.md). Sources: Mastodon documentation, Posting to your profile; Mastodon documentation, Status entity, replies_count, reblogs_count and favourites_count.

## Examples

House illustrations of the evidence and accessibility rules above; use only details actually supplied by the author.

These are illustrative drafts, not reports of real launches. Bracketed facts and links must be supplied and checked before publication; no example is publishable unchanged. All proposed tags require the live-tag check.

### Developer tool announcement

> [Tool] now shows the file that supplied each setting. I built it for debugging inherited configuration. The screenshot uses [documented fixture]; it doesn't cover environment overrides yet. Release notes and a runnable example: [link]. #DevTools

Asset brief: capture the actual setting and its source. Alt text: “[Setting] has value [value], read from [file]; environment overrides aren't shown.”

Why it works: the launch shape names behavior a developer can inspect.
The provenance rule keeps both the fixture and limitation explicit.

### B2B SaaS proof

Illustrative brief: an operations team uses invoice-matching software; customer permission and measurements still need source records.

> [Customer, with permission] used [product] to match invoice exports. In [measurement period], [defined measure] moved from [before] to [after] across [sample]. Their team still reviewed disputed matches. I work on the product; the method and exclusions are here: [link].

Why it works: the proof shape bounds the outcome with its measurement conditions.
Affiliation and the remaining manual work support an informed buying decision.

### Creator artifact

> I've put the sewing pattern for [bag] online. The instructions use [tested fabric]; I haven't checked the fit with heavier canvas. The sample photo shows the inside seam before lining. Pattern and materials notes: [link]. #Sewing

Asset brief: show the documented seam. Alt text: “Inside seam of [bag], showing [visible seam construction] before the lining is attached.”

Why it works: the artifact carries useful information without a sales preamble.
The format rule keeps the caption brief and the limitation near the link.

### Local service

Illustrative brief: a cycle-repair organizer offers puncture repairs at a community session; damaged rims need workshop assessment.

> We're taking bookings for the cycle-repair session at [venue] on [date]. Bring a bike with a puncture; we can patch inner tubes, but damaged rims need the workshop. I run the session. Access details and booking: [link]. #[VerifiedLocalTag]

Why it works: the service post answers the practical booking decision.
The scope boundary prevents an invitation from becoming a repair guarantee.

### Technical reply repair

Over-structured draft to revise: a reply with a benefits heading and an unnecessary caveats section, ending by summarizing the original post without answering its question.

> [Documented setting] controls that behavior. The example in [source] covers [supported case]; it doesn't establish what happens during [unverified condition]. I'd leave that part open until there's a trace.

Why it works: reply register stays in prose and answers the specific concern.
The provenance rule keeps uncertainty attached to the missing evidence.

## Checklist

Check the server policy, audience, mention list, quote permissions and local limits above. House delivery: post or reply, destination, approved asset and text alternative, and the person responsible for follow-up. When the server or client cannot be inspected, mark that specific check pending.
