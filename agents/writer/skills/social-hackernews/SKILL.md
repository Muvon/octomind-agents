---
name: social-hackernews
title: "Hacker News Publishing Playbook"
description: "Prepare private Hacker News briefs for Show HN, Ask HN, Tell HN, Launch HN and replies. Check eligibility and proof; the human writes the post."
license: Apache-2.0
compatibility: "Requires web access to Hacker News and linked source material."
rules:
  - content(hackernews)
  - match((?i)\bhacker\s+news\b)
  - match((?i)\bshow\s+HN\b)
  - match((?i)\bask\s+HN\b)
  - match((?i)\blaunch\s+HN\b)
  - match((?i)\btell\s+HN\b)
  - match((?i)\bpost\s+(on|to|for)\s+HN\b)
  - match((?i)\by\s*combinator\b)
  - match((?i)\bycombinator\b)
---

## Overview

Provide private source notes and diagnostics, not a draft for submission. HN forbids generated posts and generated or AI-edited comments; its moderator explicitly says not to use an LLM even for small edits to Show HN text. The human writes the title, body and replies. Don't automate posting or offer a “humanized” substitute. Sources: Hacker News Guidelines; HN moderator dang, Show HN tips, item 22336638, March 2026 update.

## Format and source rules

| Request | Private handoff |
|---|---|
| Regular link | Identify the original source and its headline. Remove site branding and gratuitous numbers, not meaningful quantities; otherwise retain the original unless misleading or linkbait. Don't editorialize. Flag video and PDF formats as the guidelines specify. Source: Hacker News Guidelines. |
| Show HN | Verify it is something the maker built that people can try; include the required prefix in the title brief. Prefer no signup barrier; for hardware, a detailed demonstration can be appropriate. A waitlist, blog post or fundraising page alone is not a Show HN. Sources: Show HN Guidelines; HN moderator dang, Show HN tips, item 22336638, March 2026 update. |
| Ask HN / Tell HN | Leave the URL field blank for a question. For a notice, house choice: first establish what the community can actually learn; don't use a text post to advertise. Send feedback about HN itself to the moderators. Sources: Hacker News FAQ; Hacker News Guidelines. |
| Launch HN | For the curated YC startup program, use the application and agreed launch route, not an improvised Launch HN headline. See [reference/post-types.md](reference/post-types.md). Source: Launch HN Instructions. |

Formatting notes, not output to paste: blank lines separate paragraphs, asterisks indicate italics, and code follows a blank line with at least two spaces of indentation. URLs normally become links except in a submission’s text field. For a Show HN, moderator guidance allows the maker’s backstory in the submission or a first comment. Sources: Hacker News, Formatting Options; HN moderator dang, Show HN tips, item 22336638, March 2026 update.

## Participation and proof

- Direct the maker to explain the artifact, actual backstory, differences and limitations in their own words. For a commercial launch, identify pricing or required onboarding before readers try it. Prefer actual project details to sales language. Sources: HN moderator dang, Show HN tips, item 22336638, March 2026 update; Launch HN Instructions.
- Do not solicit votes, comments or submissions. No staged endorsements. Respond to the strongest plausible version of a criticism and flag abuse rather than escalating it. Don't delete and repost for another chance. Sources: Hacker News Guidelines; HN moderator dang, Show HN tips, item 22336638, March 2026 update.
- The FAQ describes age, points, flags, software and moderation among ranking factors. A low score does not tell the author which factor applied. House measurement: record observed trials and bugs separately from votes or commercial outcomes; set availability from the maker’s real schedule rather than projecting a front-page window. Sources: Hacker News FAQ; Show HN Guidelines.

## Examples

Illustrative private notes: for a dependency viewer, identify the sample manifest a stranger can inspect, the observed change, and the untested private-registry case. For an invoice article, collect the source headline, permission for the case, comparable before/after records and remaining manual work. The notes diagnose missing proof; they are not prose for HN. More exercises: [reference/examples.md](reference/examples.md). Sources: HN moderator dang, Show HN tips, item 22336638, March 2026 update; Associated Press, Telling the Story, sections on quotations, corrections and fabrications.

## Checklist

The human writes independently; format eligibility, original title/source, usable demonstration and rendering follow the cited rules. House delivery: source notes, missing inputs, a contact for factual questions, and no generated title, submission, comment or coordinated engagement.
