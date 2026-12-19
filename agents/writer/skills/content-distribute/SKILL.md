---
name: content-distribute
title: "Content Distribution: Publish and Report"
description: "Publish approved content to YouTube, Instagram, TikTok, and X with platform-native metadata, then report results against baselines. Use after approval."
license: Apache-2.0
compatibility: "Needs the connected publishing tools for YouTube, Instagram, TikTok, and X, and the user's approval of the content and the publish plan."
capabilities: publish-youtube publish-instagram publish-tiktok publish-x stock image-gen variety
rules:
  - match((?i)\b(publish|schedule|upload)\b[^.!?\n]{0,80}\b(youtube|instagram|tiktok|reels?|shorts|twitter|x)\b|\bpackaging\s+(sheet|document|set)\b)
  - match((?i)\b(approved|finished|signed[- ]off|final)\b[^.!?\n]{0,60}\b(video|clip|clips|content|reel|short|footage|cut)\b)
  - match((?i)\b(thumbnail|content\s+calendar|aspect\s+ratio)\b)
  - match((?i)\b(readout|how\s+did)\b[^.!?\n]{0,80}\b(posts?|videos?|release|reels?|published|uploads?)\b|\bcompared\s+(with|to)\s+(normal|baseline|usual)\b|\bversus\s+[^.!?\n]{0,20}baseline\b)
  - match((?i)\b(performance|results)\s+(readout|report)\b)
  - semantic(publish this approved video to YouTube and TikTok, 0.72)
  - semantic(how did last week's posts perform, 0.72)
  - semantic(schedule and publish my approved posts across social platforms, 0.72)
  - semantic(write metadata and titles for uploading this video to every platform, 0.72)
  - semantic(compare this month's post results against our usual numbers, 0.72)
---

## Overview

Package finished, approved assets for the named accounts; verify what was published and report how it performed. Creating the original social copy, editing footage, buying promotion and managing replies are outside this procedure.

## Mental model

Approval of an asset is not approval of a destination, audience, or release time. An upload receipt is not proof of publication. Platform requirements below come from the named provider's documentation; approval, packaging and handoff gates are this workflow's operating contract.

## Rules

### Approval and release (workflow contract)

1. Identify the exact asset/version, account, platform, audience and desired time zone. Check the current destination's accepted media type, dimensions, duration and account permissions against the actual asset. Preview crop, readability and audio/captions. Give the violated constraint and smallest fix; do not silently edit approved creative.
2. Prepare metadata for each destination. Lead with the video's actual promise; use a call to action only when it serves the brief. Pick posting times from the user's plan or relevant account evidence, not a universal “best hour.” As an accessibility check, use accurate synchronized captions for meaningful speech and sound; review machine captions rather than assuming they are correct (W3C WAI, Captions/Subtitles). This need not mean burning text into the footage.
3. Present the plan: asset, account/platform, metadata or preview, audience, scheduled time and zone, disclosure/rights checks, and ready/blocked status. Verify permission for music and other assets, and separately check material connections and synthetic-content labelling against applicable rules. If source copy is missing, return a blocked draft plan, not an upload.
4. Publish or schedule only on the user's explicit go for that plan. A changed asset, account, metadata, visibility or schedule needs renewed approval. If the connector lacks a required setting, approval UI, status check or permission, stop that destination and identify the missing control.
5. Check the returned ID and subsequent status. Distinguish processing, scheduled, published (with audience), failed and unknown. On timeout or ambiguous response, look up status before retrying; if you cannot exclude a duplicate, stop. Record IDs, verified links if available, times and a useful error code or message, omitting secrets and private payloads. Store only authorized publish history.

### Destination-specific checks

| Destination | Requirement or documented recommendation |
|---|---|
| YouTube | Title and thumbnail tips recommend accurate, succinct titles and important words early. Description tips recommend a unique description, describing the video in the first few lines and featuring one or two main terms in title and description. Preview the actual title/thumbnail pair; there is no fixed safe truncation point across devices. |
| Instagram | Check the media type and requirements for the actual publishing path in Meta's content publishing guide. In the IG Container reference, `FINISHED` means ready to publish; `PUBLISHED` means published. Neither format choice nor hashtag count guarantees reach. |
| TikTok Direct Post | Follow the Content Sharing Guidelines: fetch current creator info, show the nickname, check allowed duration and interactions, have the creator choose privacy without a preselected value, and present applicable commercial disclosure and music/consent declarations. Unaudited clients are restricted to private accounts and `SELF_ONLY` posts. Use TikTok's Get Post Status definition for the actual flow; a private post is not a public launch. |
| X | Check the destination's supported post length with X's Counting Characters guidance, not raw string length. For an approved thread, confirm reply permissions and set the reply object's `in_reply_to_tweet_id` field in X's Manage Posts API to the preceding segment's returned ID. Stop on uncertainty; report any published prefix. |

### Performance readout

YouTube's Advanced Mode guidance compares videos at the same age. House reporting rule for all destinations: compare like formats on the same account, metric definition and elapsed window. Give post ID, observed metric, baseline cohort and size, baseline value and one bounded takeaway. Retrieve analytics or use a dated attributable export, not an unverified memory. If no comparable baseline exists, show the observation and say so; “unavailable” is not zero. A difference suggests a test, not proof that timing, the hook, or a hashtag caused it.

## Examples

- Instagram returns `FINISHED`: report “ready to publish,” not “live.” After an ambiguous publish response, check the container and media status rather than starting another upload.
- A hypothetical clip has 1,200 views at 24 hours; the account's other clips have lifetime totals only. Report 1,200 at 24 hours and no comparable baseline, not a percentage lift.

## Checklist

- [ ] The asset and exact plan are approved; all required destination controls, rights and disclosures are resolved.
- [ ] Each result has an observed status and audience; IDs, links or errors are provided only where known.
- [ ] Baseline comparisons name the cohort and observation window; missing metrics stay missing.

## Composition / References

The named provider documents govern destination-specific checks; this skill's plan format, retry policy and report fields are local safeguards, not platform mandates.
