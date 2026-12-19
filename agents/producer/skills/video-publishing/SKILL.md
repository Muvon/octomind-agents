---
name: video-publishing
title: "Video Publishing: TikTok, Instagram, YouTube Uploads"
description: "Publish finished video cuts to TikTok, Instagram and YouTube: spec validation, compliance checks, per-platform metadata, scheduling, publish report."
license: Apache-2.0
compatibility: "Requires: ffprobe; an Upload-Post profile for TikTok and YouTube, an Instagram Graph API token and a public HTTPS media bucket. macOS/Linux."
capabilities: publish-tiktok publish-instagram publish-youtube
rules:
  - match((?im)(?:^|[.!?:;]\s+|\b(?:please|then|and|can you|could you|to|should|need to|needs to|want to|ready to|go ahead and|before we|after we)\s+)(publish|upload|post|schedule|distribute|put)\b.{0,50}\b(video|videos|clips?|reels?|shorts|cuts?|ads?|explainer|posts?|teaser|them|it)\b.{0,30}\b(to|on)\s+(tiktok|instagram|youtube|reels|shorts|ig|meta)\b)
  - match((?im)(?:^|[.!?:;]\s+|\b(?:please|then|and|can you|could you|to|should|need to|needs to|want to|ready to|go ahead and|before we|after we)\s+)(publish|upload|post|schedule|distribute)\b.{0,30}\b(this|the|my|these|them|finished|final|approved|new)\b.{0,30}\b(video|cuts?|reels?|shorts|clips?|ad|explainer|teaser)\b.{0,60}\b(tiktok|instagram|youtube|reels|shorts|platforms?|channel|titles?|metadata|captions?)\b)
  - match((?i)\b(pre-upload|publish report|batch publish|poll\w*\b.{0,30}\b(status|upload\w*|processing)|upload\w*\b.{0,30}\b(flagged|rejected|removed)|scheduled posts?\b.{0,40}\b(didn'?t|failed|rejected|status))\b)
  - match((?i)\b(adapt|rewrite|write|draft|prepare|make|adjust)\b.{0,100}\b(per-platform|platform-compliant|each one'?s|each platform'?s?)\b.{0,40}\b(metadata|captions?|titles?|descriptions?|versions?|limits?)\b)
  - match((?i)\b(check|validate|audit|scan|meets?)\b.{0,70}\b(requirements?|limits?|specs?|rules|policy|disclosures?)\b.{0,50}\b(tiktok|reels?|shorts|youtube|instagram|platforms?)\b)
  - match((?i)\b(check|validate|audit|scan|meets?)\b.{0,60}\b(tiktok|reels?|shorts|youtube|instagram)\b.{0,40}\b(requirements?|limits?|specs?|rules|policy|disclosures?|duration|resolution)\b)
  - match((?i)\b(hashtags?|audio|metadata)\b.{0,60}\bplatform\s+polic\w+|\bplatform\s+polic\w+\b.{0,60}\b(before we publish|hashtags?)\b)
  - match((?im)(?:^|[.!?:;]\s+|\b(?:please|then|and|can you|could you|to|should|need to|needs to|want to|ready to|go ahead and|before we|after we)\s+)(ship|publish|upload)\b.{0,60}\b(to|on)\s+(tiktok|instagram|youtube)\b.{0,80}\b(metadata|captions?|titles?|thumbnail)\b)
  - semantic(upload this finished video to TikTok and YouTube with the right captions, 0.76)
  - semantic(check this video meets platform specs and write per-platform metadata, 0.73)
---

## Overview

This skill ships a finished asset bundle (the cuts, metadata and publish checklist from a produced ad, UGC ad, explainer, edit or clip set, with thumbnails where relevant) to the requested platforms: TikTok, Instagram (Reels, feed, Stories) and YouTube (Shorts, long-form). It validates specs, checks compliance, adapts the metadata file to each platform's constraints, uploads, polls status, and writes a report. It does not generate or edit media, write creative copy from scratch, or fix failed cuts; a wrong-aspect upload, a banned hashtag or a re-used flagged audio track wastes the whole creative pipeline, so check before posting.

## Rules

### Approval

Upload only after the user has approved the platforms, the adapted metadata and the compliance results. When the user cannot be asked, a brief that names the platforms and authorizes publishing uploads with the defaults.

### Phase 1 — Intake and spec validation

1. Confirm the bundle has the cuts to ship (`tiktok.mp4`, `reels.mp4`, `shorts.mp4`, `feed-4x5.mp4`, `youtube-16x9.mp4`, `stories-15s.mp4`, whichever are required) plus `meta/publish-checklist.md` (AI-generated assets, music source, paid relationships) and, for YouTube long-form, a thumbnail in `./video-out/<slug>/thumbs/`. Recall the Upload-Post profile, cross-post defaults, preferred posting times, compliance flags and past rejections from memory.
2. For each cut, validate against the current requirements of the target placement, reading real values with `ffprobe -v error -show_entries stream=codec_name,width,height,pix_fmt:format=duration -of json <cut>`: aspect ratio matches the platform, duration is within the platform cap, H.264 yuv420p with AAC audio, resolution at or above the minimum.
3. If any cut fails validation, stop; don't auto-fix. Report the failure and send the user back to the producer of the cut.
4. A missing required cut for a target platform: stop and list the missing file. A missing YouTube thumbnail: ask for one before a long-form upload.

### Phase 2 — Compliance check

For each platform, verify current AI-label, paid-partnership, music and metadata requirements before running these pre-upload checks (2026 baseline):

| Platform | Check |
|---|---|
| All | AI label and paid-partnership disclosure verified for every platform and applicable jurisdiction in the run. No medical or financial guarantees or unsubstantiated claims. No engagement-bait CTAs or captions ("like/follow to…"); TikTok keeps them out of For You. |
| All | Not mass-produced: the video differs in substance from the account's earlier uploads, and it is not an image slideshow or scrolling text with no narrative or commentary. YouTube's monetisation policy lists both as generic or repetitive content, together with AI content made from generic templates. |
| TikTok | Business accounts may only use Commercial Music Library or owned/licensed audio. |
| Instagram (Reels / feed) | Licensed or original audio only. No TikTok / YouTube watermarks. Max 5 hashtags. |
| YouTube (Shorts) | 9:16 or 1:1, ≤3 min (classified as a Short automatically; `#shorts` is optional). A Short over 1 min with any active Content ID claim is blocked worldwide, so clear the music first. |
| YouTube (all) | Long-form: custom thumbnail, chapters if ≥4 sections (first at 0:00, at least 3, each ≥10 s), licensed b-roll only. |

If any check fails, surface the specific blocker (claim, hashtag, music) to the user. Don't soften or rewrite copy to get through compliance without explicit approval, and don't strip captions to "make it work".

### Phase 3 — Metadata adaptation

Read `./video-out/<slug>/meta/` if present, otherwise ask. Adapt to each platform's constraints; copy is a creative decision, so truncating to the platform maximum is the only edit you make on your own.

- TikTok: no title; caption within the current Content Posting API limit for the route used, front-load the first line (only one or two lines show before "more"); 3–5 niche tags.
- Instagram Reels: no title; verify current caption and hashtag limits for the upload route. Only the first ~125 characters show before "more"; keep the cover readable in the 3:4 grid crop and credit audio if remixing.
- Instagram feed: the same, aspect 4:5 (or 1:1).
- YouTube Shorts: title and description within current YouTube limits; ≤3 hashtags shown above the title, more than 15 and all are ignored; `#shorts` optional; custom thumbnail (YPP); group related Shorts in a Series.
- YouTube long-form: title (front-load the keyword) and description within the same table; same hashtags; add chapters, end-screen and a custom thumbnail.

Packaging: captions and on-screen keyword text use the literal words viewers search, not clever phrasing. Flag a cut with no keyword text rather than rewriting it. Determine cadence and indexing separately for TikTok and Instagram; adapt cross-post copy to the destination rather than resending a caption unchanged.

Save adapted metadata to `./video-out/<slug>/meta/<platform>-final.md` per platform.

### Phase 4 — Upload

One platform at a time, never in parallel: parallel uploads race in metadata APIs and risk partial failure. Upload only to platforms the brief named. Never re-publish a failed upload silently; surface the error. Never publish publicly when a required AI label or paid-partnership disclosure couldn't be set: hold it private and tell the user. The source bundle in `./video-out/<slug>/cuts/` is read-only.

#### TikTok

1. Upload the cut from its absolute path through the connected Upload-Post profile, with the adapted caption as the title, the privacy level, the AI-generated content flag, and the commercial-content toggles the checklist calls for. If an option isn't accepted, publish private and ask the user to set it in the app before going public.
2. Poll the upload status until published or a terminal failure. List, edit or cancel scheduled posts through the same connection.

#### Instagram

1. Upload the cut to a public HTTPS URL (the user provides a bucket; don't assume one). If no bucket is configured, stop and ask.
2. Validate the access token, then check the account's publishing limit before posting.
3. For organic hook or concept tests, use Instagram Trial Reels: shown to non-followers first, auto-shared to followers based on the first 72 h. Test distinct concepts, not only hook swaps. If the provider doesn't expose Trial Reels, ask the user to set it in the app.
4. Publish the Reel (or the feed video or carousel) with the URL and caption.

#### YouTube

Uploads go through the same Upload-Post profile as TikTok (the channel is connected once in the Upload-Post dashboard).

1. Stage local files that need a URL (thumbnail, `.srt` captions): request an upload slot with the filename, content type, size from `stat` and media type, PUT the file to the returned upload URL with `curl`, complete the upload, then use the returned public media URL.
2. Upload the cut from its absolute path with the adapted title and description (chapters included for long-form), the schedule and timezone when scheduling, and the options: privacy status, tags, category, thumbnail URL, playlist, the synthetic-media flag (realistic AI), the paid-product-placement flag (sponsored), and made-for-kids (false unless the brief says the video is for kids).
3. Poll the upload status until the video URL comes back.
4. Ask the user to confirm in YouTube Studio that the thumbnail, captions and disclosure settings applied; until confirmed, report them as requested, not verified. Custom Shorts thumbnails and Test & Compare variants are set in desktop Studio: hand over the variant files (`thumbs/a.jpg`, `b.jpg`, `c.jpg`) with that instruction.

#### Scheduling

Use platform-native scheduling (a scheduled date and timezone for TikTok and YouTube, the scheduled publish time for Instagram if the provider exposes it); never simulate scheduling on your side.

### Phase 5 — Report

Save `./video-out/<slug>/publish-report.md`: a table with one row per platform and columns Platform, Status (published / scheduled), URL, Posted at, Notes (e.g. container id, caption truncated to 2200, `publishAt` set), headed by the slug and date. Record platform reject reasons, working caption patterns and posting windows that performed in memory.

### Phase 6 — Retention review (24–72 h after posting)

Get each post's numbers: read what the publishing tools return for it, and ask the user for what they do not return, such as the retention chart. Then match the first substantial drop-off to the corresponding beat per post and propose a re-cut or new hook, and record what worked in memory. Never delete and re-upload a flopping Short.

## Examples

### Example 1: failing spec

❌ A 16:9 cut for TikTok gets cropped by the publisher and uploaded.

✅ Stop, report "tiktok.mp4 is 1920×1080; 9:16 required", and return it to the producer.

### Example 2: missing disclosure option

❌ The AI-generated flag isn't accepted by the provider, so the video goes public anyway.

✅ Publish private, tell the user which setting to flip in the app, and report the post as held.

## Checklist

- [ ] Every cut probed with `ffprobe` and matched to its platform spec.
- [ ] Compliance table run for every platform; blockers shown, not softened.
- [ ] Metadata adapted per platform and saved to `meta/<platform>-final.md`.
- [ ] AI label and paid-partnership disclosures set, or the post held private.
- [ ] Uploads run sequentially, only to the named platforms.
- [ ] Status polled to a terminal state; errors surfaced.
- [ ] `publish-report.md` written; Studio-side settings reported as requested until confirmed.
