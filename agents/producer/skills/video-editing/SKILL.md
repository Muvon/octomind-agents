---
name: video-editing
title: "AI Video Editing: Captioned Shorts and Ad Variants"
description: "Edit existing footage into captioned shorts: silence cuts, reframes, b-roll, ad variants, single edits like trims and joins. Use for cutting raw video."
license: Apache-2.0
compatibility: "Requires: ffmpeg (libass build for captions and text), auto-editor, python3, whisper-ctranslate2; Node.js for Remotion motion graphics. macOS/Linux."
capabilities: video-editing thumbnails voice music stock
rules:
  - match((?im)(?:^|[.!?:;]\s+|\b(?:please|then|and|can you|could you|to|should|need to|needs to|want to|ready to|go ahead and|before we|after we)\s+)(edit|cut|trim|re-?cut|re-?frame|reframe|clean up|tighten)\b.{0,50}\b(footage|recording|talking[- ]head|vlog|raw (video|clip)|founder video|ugc delivery|podcast|webinar|keynote|interview|livestream|stream|vod)\b)
  - match((?i)\b(jump cuts?|punch[- ]ins?|silence (removal|cut)|dead air|b-?roll (inserts?|footage)|(silences?|filler words?)\b.{0,30}\b(out|cut|remove)\w*)\b)
  - match((?i)\bhook swaps?\b|\b(re-?cut|variants?|versions?|cut-?down)\b.{0,40}\b(winning|best[- ]performing|top[- ]performing|best)\s+(ad|video|creative)\b|\b(our|my)\s+best\s+(ad|performing\s+ad)\b.{0,80}\b(versions?|hooks?|cut)\b)
  - match((?i)\b(vertical|9:16)\s+clips?\b|\bclips?\.md\b|\b(standalone|quotable|self-contained)\s+(moments?|segments?|answers?|bits?)\b|\b(render|reframe|batch-render|pull|mine|pick out)\b.{0,55}\b(clips?|shorts|moments|bits)\b)
  - match((?im)(?:^|[.!?:;]\s+|\b(?:please|then|and|can you|could you|to|should|need to|needs to|want to|ready to|go ahead and|before we|after we)\s+)(trim|join|concat\w*|re-?encode|append|cut|extract|burn)\b.{0,40}\b(video|clip|mp4|mov|file|still\s+frame|text|ending|silences?)\b)
  - match((?i)\bburn\s+(in\s+)?(the\s+|a\s+)?(on-screen\s+|price\s+)?(text|disclaimer)\b.{0,60}\b(into|onto|on)\s+(the\s+)?(lower third|finished|final|/)|\badd\s+the\s+text\s+['"‘]|\bre-?encode\b.{0,40}\b(specs?|upload)\b|\bapply\s+(a\s+|one\s+|single\s+)?(precise\s+)?edit\b)
  - semantic(edit my raw footage into a captioned short, 0.76)
  - semantic(cut the silences and add zooms and b-roll)
  - semantic(trim and join these video files and reframe them to vertical, 0.71)
---

## Overview

Most marketing video work starts from footage that already exists: a creator's talking head, a founder recording, a product demo, a UGC delivery, a clip someone generated, or last month's winning ad. This skill is the edit pipeline for that footage. It turns it into captioned, platform-ready shorts (a 9:16 master plus feed cut-downs), re-cuts a winner into new variants, or applies one requested edit to a finished file. It uses tested tools in a fixed order so the result looks edited rather than assembled: auto-editor for cuts, vetted ffmpeg recipes for reframes, punch-ins, cutaways and the audio mix, and the `video-captions` script for captions. Every command lives in `references/ffmpeg-recipes.md` (absolute path listed under Skill Resources); read it before the first edit step.

It does not cover generating new footage or avatar ads, long-form explainers, or publishing. Selecting standalone highlights from a long recording is a separate task.

## Mental model

An edit is a chain of files, each the output of one decision: transcript → edit decision list → cut → reframe → visual rhythm → audio mix → loudness → captions → encode. Every step writes into `./video-out/<slug>/`, so any step can be redone without redoing the rest.

TikTok recommends testing a DIY or not overly polished look for its performance ads; match the look to the brief and placement. Spend effort on the story (hook, payoff, pacing), planned captions, and distinct variants, not on effects.

Don't write custom frame-by-frame pipelines (moviepy, PIL, OpenCV loops). Every step below has a tested command; compose those.

## Rules

### Single-edit mode

The request names one operation on an existing file (burn these exact text lines, trim, join, append an end card, extract a frame, re-encode to a platform spec): do only that operation, skip the story steps and the approval wait.

1. Probe the input: resolution, frame rate, duration, audio streams.
2. Apply the matching recipe; burned-in text uses the given lines verbatim, inside the verified safe zone for the target placement.
3. QA: extract frames where the edit shows (each text line, each join, the last frame), open and look at them; probe the output and confirm duration, resolution and audio survived.
4. Write to the exact output path requested; return that path with the probe result and the QA frame paths.

### Footage → short

1. Ingest: locate the footage (paths given, or `./video-out/<slug>/raw/`), copy sources into `raw/`, probe resolution, frame rate, rotation, duration and loudness. Ask only for what is missing: platform(s), goal, organic or paid, CTA, brand font and colors, a reference edit to match. Defaults: 9:16 master, `pop` captions. If the footage is unusable (clipped audio, wrong orientation, too short for the brief), say what is wrong and the fix before editing.
2. Transcribe the raw audio with word timestamps (`whisper-ctranslate2 ... --word_timestamps True --output_format json`). Read it and write `./video-out/<slug>/edit.md`: the opening hook line (e.g. in the first 1.5–3 s), the payoff, the last line (written with the hook: end right after the payoff, loop-friendly), mid-video re-hook points at likely drop-off moments, keep ranges, cuts (flubs, repeats, filler, dead context) with timestamps and reasons, emphasis words for punch-ins, cutaway slots and what each shows, and the on-screen hook text. Record the caption plan: any explicit opt-out, retained speech and meaningful sounds, existing captions, and which text is editorial. For a trend adaptation or repost, add the transformation: what the cut adds that the source does not.
3. Show `edit.md` and wait for approval before cutting.
4. Clean the voice if it was recorded on a phone or in a room (voice cleanup recipe; a voice isolation tool only for heavy noise, on the final selects).
5. Cut: `auto-editor raw/clip.mp4 --margin 0.15s --cut A,B --cut C,D -c:v libx264 -crf 16 -o work/cut.mp4` — silence removal plus one `--cut` per flub range from `edit.md` (`3.2sec,3.6sec`). Keep 0.1–0.2 s of air so speech still breathes.
6. Reframe to the target aspect: face-centred crop for talking heads, blurred fill for screens and wide shots.
7. Visual rhythm: cut when the viewer needs a change; hold the evidence and text long enough to follow. Examples: changes every 2–3 s, hard 110–120% punch-ins on emphasis words (times from the transcript), b-roll cutaways of 1–3 s showing the product in use (the user's b-roll first, then Pexels via `searchVideos` / `downloadVideo`, otherwise list the gap), and text cards for numbers and lists. For talking heads, the speaker's face can carry the hook.
8. Audio: SFX on cutaway entries only (one whoosh or pop, not every cut; generated with `music` when no library exists). Music bed ducked under the voice, or none for UGC-style; licensed or generated music only.
9. Loudness: two-pass to -14 LUFS integrated, -1 dBTP.
10. Captions and hook box: follow the caption plan. For captioned cuts, run `video-captions` only after the cut and mix are final; use measured word times for retained speech and cue times for meaningful sounds. Presets: `pop` default, `box` for a native lo-fi look, `clean` for 16:9. Write the SRT sidecar; place or correct timed captions in built compositions and burn only onto footage. Do not duplicate existing captions; flag any baked-in captions that conflict with an opt-out and cannot be removed. The editorial hook box is independent of captions: use `--hook` when running the caption tool, or place it in the edit when not.
11. Encode to the verified target placement spec; export 4:5 and 1:1 cut-downs, rechecking caption timing against each final mix and layout at each size where planned. Bundle caption files only for captioned cuts. Render the cover with `video-thumbnail render <hook frame> --format reels --layout top --text "<hook text>"` (a 16:9 cut also gets a `--format youtube` thumbnail).
12. QA: watch each final cut, then open frames at the hook, every cutaway, the CTA, and the cover preview. Check loudness, caption safe zones and caption script warnings where applicable. Check readability and that the essentials work muted; separately verify caption content and sync against the final audio using timestamped sound-on playback or measured timings. If an image can't be read, list the frame files for the user; flag missing hold or sync evidence as `Timing unverified` rather than passing the cut.

### Edit conventions

Examples, with the strength of their evidence, not organic timing mandates. Let the story, readable holds and the account's own retention and hook-rate data guide the cut.

| Convention | Example or guidance | Evidence |
|---|---|---|
| Hook | Draft spoken and on-screen hooks in the first 1–3 s when the format uses both. For TikTok performance ads, introduce the proposition within 3 s; showing the product or brand is one way. | Drafting example; TikTok performance-ad guidance for proposition timing |
| Captions | Social shorts: sync speech and meaningful sounds by default unless the brief opts out; other formats: caption or subtitle when requested. Keep captions readable and inside the safe zone. | Producer caption plan |
| On-screen text pace | TikTok suggests 5–10 words/sec for performance-ad overlays. Treat it as an overlay example, not a caption speed or universal cap; cut text or extend the hold if it isn't readable at phone size. | TikTok performance-ad guidance |
| Ending | Ads: CTA on a held frame or card, not a fade. Organic: end right after the payoff, last frame flows back into the hook | TikTok-cited recall data; practitioner |
| Length | By platform and goal (next section); ad length follows the platform's ad spec and the creative test | Measured, per platform |
| Visual change | Every 2–3 s | Practitioner |
| Punch-ins | 110–120%, hard cut on an emphasis word | Practitioner |
| B-roll | 20–40% of runtime, 1–3 s each, product in use | Practitioner and vendor |
| SFX | Only on cutaway entries and reveals | Practitioner |
| Music | Ducked under voice; about -18 dB or off for UGC | Practitioner |
| Look | Test a DIY or not overly polished look for TikTok performance ads if it suits the brief. | TikTok performance-ad guidance |

### Length by platform and goal

Descriptive data, not targets; let the account's own retention overrule it, and let the story set the length.

- TikTok organic: videos over 60 s got 43.2% more reach (Buffer, 1.1M videos, 2025-03, measured). US TikTok Creator Rewards needs videos of at least 1 min (official terms, 2026-07-20).
- YouTube Shorts: 11–20 s had the highest median views (quso.ai, 508k posts in the full dataset; Shorts subset size unstated, 2026-06, measured).
- Instagram Reels: videos up to 3 min can reach non-followers (reported platform guidance, Instagram Help via Socialinsider, 2026-07).
- Paid ads: length follows the platform's ad spec and the creative test; put the hook and proposition in the first 3 s.
- Don't pad to hit a length, and don't cut a payoff to fit one.

### Iterating a winning ad

- Hook swaps: same body, new first 1.5–3 s (new spoken line, new opening shot, or new hook text). Ship 3–5 clearly different hooks, not wording tweaks, plus distinct concepts (different angle, format, or opening scene): Jon Loomer's Meta Andromeda guidance says ad variations should differ significantly, not subtly, so concept variety is what widens the test (directional).
- Re-cuts: length variants from the same selects, chosen by platform and goal; tighter pacing; a different CTA.
- Resizes: 9:16 master, then 4:5 and 1:1 for feeds; re-caption at each size only where planned.
- Claims and the offer stay exactly as approved.
- Name every file `YYYYMMDD_concept_angle_hookID_format_len_vN` (e.g. `20261024_founder_pain_h3_9x16_30s_v1.mp4`) and list each variant in `meta/variants.md` with what changed.

### Retention review of a flop

After about 24–72 h, compare the retention curve with the cut and mark the first substantial drop-off, then re-cut or re-hook the drop-off spot as a new variant and record what worked in memory. Never delete and re-upload a flopping Short.

### Integrity

- Cuts tighten what the speaker said; they never splice words into a claim, testimonial or result the speaker did not make.
- Creator footage used in paid ads needs the creator's usage rights; paid partnerships carry the platform's partnership label.
- Brand content uses licensed, owned or generated music, never trending sounds.
- Reused material needs a transformation (TikTok guidelines, YouTube Shorts originality update of 2026-10-01, Instagram aggregator rules); watermarks and credits don't count.

### Tool choice

| Need | Use |
|---|---|
| Silence cuts, filler and flub ranges | auto-editor |
| Reframes, punch-ins, cutaways, text cards, audio mix, loudness, encodes | ffmpeg recipes in `references/ffmpeg-recipes.md` |
| Captions and hook box | `video-captions` script |
| Kinetic type, animated graphics, smooth camera moves, many templated variants | Remotion (`npx create-video@4.0.538 --yes --blank`, `npx remotion render`) |
| Hand-off to a human editor | `auto-editor raw.mp4 --export premiere` (or `resolve`, `final-cut-pro`) plus `edit.md` |
| Translated subtitles, per-language burn-ins, dubbed voice-over of a finished cut | Localize only after the source edit is locked |

Keep generation loss low: intermediates at `-crf 16 -preset veryfast`, one final encode at the platform preset, and never re-encode a file that is only being remuxed (`-c copy`).

## Examples

### Example 1: silence cutting

❌ A Python loop that detects quiet frames with numpy and writes kept frames through moviepy. Slow, drops audio sync, and loses quality on every pass.

✅ `auto-editor raw/clip.mp4 --margin 0.15s -c:v libx264 -crf 16 -o work/cut.mp4`, then `--export v1` if the kept ranges are needed for planning.

### Example 2: captions before the cut

❌ Transcribe and caption the raw recording, then cut silences: every caption after the first cut drifts.

✅ Transcribe the raw file only to plan cuts; caption the final mixed file.

### Example 3: a splice that invents a claim

❌ Joining "we cut costs" from minute 2 with "by 80%" from minute 9 into one sentence.

✅ Keep the speaker's sentences whole; cut between sentences, never inside a claim.

## Output format

`./video-out/<slug>/`: `edit.md`, `raw/`, `work/` (intermediates), `broll/`, `sfx/`, `music/`, `captions/` (`vo.json`, `captions.ass`, `captions.srt`), `cuts/` (`master-9x16.mp4`, `feed-4x5.mp4`, `feed-1x1.mp4`, variants), `thumbs/` (`cover-reels.jpg`, previews), `meta/` (`variants.md`, `publish-checklist.md` with music source and any disclosure).

## Checklist

- [ ] `edit.md` written before cutting: hook, payoff, keep ranges, cuts with reasons.
- [ ] Cuts made with auto-editor and recipes; no custom frame-processing code.
- [ ] Hook and subject clear early (e.g. in the first 3 s); essential information works without speech.
- [ ] Visual changes serve the story (e.g. every 2–3 s); cutaways show the product in use where relevant.
- [ ] Voice clear over music; loudness about -14 LUFS, true peak ≤ -1 dBTP.
- [ ] Caption plan followed on each cut, including opt-outs; where captioned, no duplicates, readable holds inside the safe zone, and speech and sound cues verified against the final mix.
- [ ] Encode verified for the target placement; only captioned cuts include caption files; cover frame saved.
- [ ] Variants named by the convention and listed in `meta/variants.md`.
- [ ] Length chosen for the platform and goal; organic delivers the payoff without padding and can loop where it suits the ending.
- [ ] Variants include distinct concepts, not only hook swaps.
- [ ] After posting: retention drop-off second found and re-cut or re-hook done.

## Composition / References

- `references/ffmpeg-recipes.md` — tested commands for every step above.
- [auto-editor options](https://auto-editor.com/ref/options)
- [TikTok creative best practices](https://ads.tiktok.com/help/article/creative-best-practices)
- [ffmpeg filters](https://ffmpeg.org/ffmpeg-filters.html)
- [Buffer: longer TikToks get more views](https://buffer.com/resources/longer-tiktoks-get-more-views-data) — 1.1M videos, over 60 s +43.2% reach (measured, 2025-03).
- [quso.ai video retention benchmarks](https://quso.ai/research/video-retention-benchmarks) — 508k posts in the full dataset (Shorts subset size unstated), Shorts 11–20 s highest median views (measured, 2026-06).
- [TikTok Creator Rewards program terms (US)](https://www.tiktok.com/legal/page/global/creator-rewards-program-us/en) — US eligibility needs videos of at least 1 min (official, 2026-07-20).
- [Instagram Reels length (Instagram Help via Socialinsider)](https://www.socialinsider.io/blog/instagram-reels-length/) — non-follower reach for videos up to 3 min (reported, 2026-07).
- [Jon Loomer: Meta Andromeda creative diversification](https://www.jonloomer.com/meta-andromeda-creative-diversification/) — variations should differ significantly, not subtly (directional, 2025-10-20).
