---
name: video-spec-sheet
title: "Video Spec Sheet: Platform Specs and Safe Zones"
description: "Platform video output specs: aspect ratio, length, codec, bitrate, safe zones, ffmpeg presets for TikTok, Reels, Shorts, YouTube. Use to check an export."
license: Apache-2.0
compatibility: "Stack-agnostic."
rules:
  - match((?i)\b(aspect\s+ratio|safe\s+zone|codec|bitrate|platform\s+specs?|9:16|16:9|1:1|4:5)\b) match((?i)\b(video|footage|reels?|shorts?|tiktok|ffmpeg|youtube)\b)
  - semantic(what dimensions should I export this video at)
  - semantic(safe export settings for TikTok or Reels)
  - semantic(what are the platform specs for short-form video)
  - semantic(which codec and bitrate should I use for vertical video)
  - semantic(why does my video get cropped on Instagram)
  - match((?i)\b(export\w*|render\w*|upload\w*)\b.{0,40}\b(tiktok|reels?|shorts|instagram\s+stories)\b)
---

## Overview

Choose the destination before generating or cutting footage. Return one row per placement with a source for its constraints and the measured properties of the file. A platform recommendation, upload limit and production choice belong in separate columns.

## Mental model

“Instagram video” is not a specification. Ask whether this is an organic Reel, a Story or a particular ad placement; distinguish a native upload from an API post. A legal upload may still be cropped, obscured or ineligible for a particular distribution surface. If the current spec or uploader is unavailable, mark that field unverified.

## Rules

### Fill out a placement row

Record destination, account/upload route, aspect, canvas, runtime, frame rate, codec/container, bytes/bitrate, audio, caption delivery and UI/cover crop. For each acceptance limit write the publisher, document or uploader field and date checked. Leave an unspecified field blank; don't silently turn a house preset into a minimum. These scoped lookups give starting points:

| Destination | What to check and how to decide |
|---|---|
| TikTok organic / Direct Post | The developer reference “Query Creator Info” returns the account's actual limit in `max_video_post_duration_sec`. For API captions, use the Direct Post reference's `title` field and length units. Do not substitute the API limit for the app's. |
| TikTok auction in-feed | “TikTok Auction In-Feed Ads” distinguishes Spark from Non-Spark. For Non-Spark, vertical 9:16 at least 540×960 is recommended; 16:9 and 1:1 have different minimum dimensions. The published duration/size caps are 10 minutes and 500 MB. Confirm the specific buy and download its safe-zone file: dimensions, caption length and extra formats affect the overlay. |
| Instagram organic Reels | Instagram Help, “Reel size and aspect ratios on Instagram”: 1.91:1 through 9:16, minimum 30 fps and 720 pixels resolution. “Record a reel on Instagram” distinguishes the recording limit from recommendation eligibility; check both if discovery matters. Preview the profile cover crop separately from playback. |
| Instagram/Facebook paid Reels, Stories or feed | Use Meta Ads Guide for the exact placement, creative type and objective, then the Ads Manager preview. Don't copy a Reels image ad's protected bands to a Story video. For an organic Facebook upload use the account's composer, not an ad cap. |
| YouTube Shorts | “Understand three-minute YouTube Shorts”: current square or vertical uploads up to three minutes qualify by duration and aspect. For historical uploads check channel type and upload date. A Short longer than one minute with an active Content ID claim is blocked globally; shortening it is not rights clearance. |
| YouTube conventional video | “YouTube recommended upload encoding settings” recommends MP4, H.264 progressive, Fast Start and the recorded frame rate. One recommended audio option is AAC-LC, 48 kHz; reference SDR 1080p video rates are 8 Mbps at 24/25/30 fps and 12 Mbps at 48/50/60 fps. These are recommendations, not all-platform limits. “Upload YouTube videos” distinguishes the 100-character title from the 5,000-character description. |
| Other placements | Use LinkedIn Help “Video sharing troubleshooting” for the relevant upload route, Pinterest Help “Review Pin specs” for organic Pins (not ad specs), X Help “About longer videos for Premium subscribers” for the account tier, and Snapchat for Business “Single Image or Video Ads” for that ad format (not Spotlight). For a web hero, use the site's brief and measured download budget, not a social upload cap. |

### Protect what the viewer must see and hear

- Overlay the actual target placement's safe-zone template where available. Preview the cut with captions, action rail, CTA and long description in place; repeat for each crop. Reposition text away from controls, faces and details needed to understand the shot. There is no shared pixel margin for every device.
- Use synchronized captions for dialogue and meaningful non-speech audio (W3C WAI, “Captions/Subtitles”). Use a supported closed track when appropriate; use open captions when delivery calls for them. Check the actual positioning and legibility on a phone; no universal font size, word-animation or reading-speed preset establishes accessibility.
- For an AI shot, first check the active generation tool's schema and pricing: aspect, duration, resolution, audio, and cost. Model names and limits are provider-specific. Frame the subject for all intended crops, keep the source master and reframe each cut deliberately. Don't promise that an upscale recovers missing detail.
- Preserve a record of original footage, generated material and music licences. TikTok Help “Commercial use of music on TikTok” recommends its Commercial Music Library for brand promotion; outside it, verify the necessary rights. For synthetic material use the destination's current disclosure control (e.g. YouTube Studio's AI-use survey), not the assumption that metadata will or won't survive export. In the local `short-video` workflow the `visuals` step specifies 30 fps for motion beats; `package` requires a cover, post metadata, disclosure/rights checklist and no upload. Those are job requirements, not universal platform rules.

### Encode, measure and preview

Here is a house preset for a square-pixel SDR source going to a vertical proof, not a guarantee of ad acceptance. It fits and pads rather than cropping; for a full-bleed brief reframe the shot instead. FFmpeg's “scale” and “pad” filter help explains the geometry; choose delivery frame rate, bit rate and audio layout from the actual target. CRF controls quality, not a fixed bitrate or file-size ceiling.

```bash
ffmpeg -i source.mp4 \
  -vf "scale=1080:1920:force_original_aspect_ratio=decrease:force_divisible_by=2,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,setsar=1" \
  -c:v libx264 -pix_fmt yuv420p -crf 21 \
  -c:a aac -b:a 128k -ar 48000 -ac 2 -movflags +faststart cut.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,pix_fmt,avg_frame_rate,sample_rate,channels:format=duration,size -of json cut.mp4
```

For a square or landscape proof change both scale and pad dimensions together. Inspect the FFprobe report against the placement row; where bitrate matters, inspect the reported stream bitrate or use the platform's required measurement. Listen for clipping and intelligibility; use the specified loudness target if one exists. Don't certify an encode by an assumed cross-platform LUFS value.

## Examples

- A 24 fps landscape master is going to YouTube and an Instagram Reel. Keep the recorded frame rate for YouTube; make a separate vertical cut meeting the Reel's frame-rate guidance. Preview the reframed action and cover instead of stretching the landscape shot.
- A TikTok ad preview hides the bottom subtitle. Don't move all subtitles to a fixed percentage. Apply the correct template for this ad's caption and format, reposition the affected text and preview it again.

## Checklist

- [ ] Separate rows for each actual delivery surface; current requirements distinguished from suggested settings and unverified fields.
- [ ] Measured canvas, runtime, streams and file size fit the chosen placement; crop, captions, cover and audio reviewed.
- [ ] Rights, disclosure and metadata checked for the account and upload route. Any missing preview or rights evidence is reported.
