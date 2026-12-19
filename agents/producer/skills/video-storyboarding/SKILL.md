---
name: video-storyboarding
title: "Shot List and Storyboard: Beat-by-Beat Video Planning"
description: "Plan a beat-by-beat video storyboard and shot list: framing, motion, transitions, music brief, asset checklist, reference frames. Use after a script."
license: Apache-2.0
compatibility: "Stack-agnostic; reference frames need an image generation tool."
rules:
  - match((?im)(?:^|[.!?:;]\s+|\b(?:please|then|and|can you|could you|to|should|need to|needs to|want to|ready to|go ahead and|before we|after we)\s+)(plan|planning|draft|create|build|produce|make|deliver|need|write|turn|storyboard)\b[^.]{0,30}\bstory-?boards?\b|\bstory-?boards?\s+(for|with|of)\b.{0,40}\b(reference|frames?|shots?|music|sound|transitions?)\b)
  - match((?im)(?:^|[.!?:;]\s+|\b(?:please|then|and|can you|could you|to|should|need to|needs to|want to|ready to|go ahead and|before we|after we)\s+)(plan|build|make|write|create|draft|produce|deliver|need)\b.{0,30}\b(shot[- ]by[- ]shot|shot\s+list|beat\s+sheet|asset checklist|reference frames?)\b)
  - match((?im)(?:^|[.!?:;]\s+|\b(?:please|then|and|can you|could you|to|should|need to|needs to|want to|ready to|go ahead and|before we|after we)\s+)(plan|break down|lay out)\b.{0,30}\b(the\s+|every\s+|each\s+)?shots?\b)
  - match((?i)\b(on-screen text positions?|transitions?)\b.{0,60}\b(plan|vertical|video)\b|\bplan\b.{0,40}\b(on-screen text|transitions)\b)
  - match((?im)(?:^|\b(?:please|can you|could you|need to|want to)\s+)storyboard\b)
  - match((?i)\b(shot\s+list|reference\s+frames?|music\s+(and\s+sound-design\s+)?brief|beat\s+by\s+beat)\b.{0,60}\bstory-?boards?\b)
  - match((?i)\b(i\s+want|need|give\s+me|with)\s+(a|an)\s+shot\s+list\b|\bplan\s+out\b.{0,30}\b(visuals?|shots?)\b)
  - semantic(plan every shot of this ad with framing, motion and transitions, 0.80)
  - semantic(turn this script into a storyboard with reference frames)
  - semantic(build a shot list and music brief before we generate visuals, 0.71)
---

## Overview

This skill turns a brief or a finished script into a frame-accurate storyboard: shot list, framing, motion, on-screen text positions, audio bed, transitions, and an asset checklist, with optional generated reference frames per beat. It produces plans and reference frames, never finished video. It does not write the script, generate clips, voice or music, stitch, or publish.

## Rules

### Workflow

1. Intake. Read the script at `./video-out/<slug>/script.md` if one exists. If not, ask for the brief (subject, audience, platform, length, and any framework or hook), or ask the user to provide or generate the script first. Recall brand voice and tone notes from memory. A framework is optional for non-ads.
2. Use the opening beat to orient viewers and make the reason to keep watching clear. Verify aspect, fps and safe zones for the placement. For social shorts, reserve a safe-zone caption area and plan captions synchronized to speech and other audio needed for understanding unless the brief explicitly says otherwise; for other formats, follow the brief. Plan voiceover, music or sound effects only when they serve the story; carry the approved tone into any voiceover. See [W3C WAI on planning accessible audio and video](https://www.w3.org/WAI/media/av/av-content/) and [synchronized captions](https://www.w3.org/WAI/media/av/captions/).
3. Break the script into beats at meaningful changes in action or information. Use one camera setup or cut per shot entry; split an “and then” when the framing, action or cue changes. A 1.5–3s opening, 8–18 beats per 30s for a short or 15–30 beats per minute for long-form are optional drafting examples, not quotas. Hold each setup long enough to read, follow a step or understand a result. Cut or combine beats that add nothing; never pad or speed through a needed hold to hit a count.
4. Design each beat: framing (close / medium / wide), motion (static, zoom-in, push-in, whip-pan, handheld, dolly), subject, on-screen text and position, transition into the next beat, audio cue. Present the beat list and wait for sign-off before generating frames.
5. Music and sound design: brief the soundtrack (genre / BPM / mood / where it ducks) and the SFX layer (whooshes on cuts, risers on the offer, impacts on stat reveals).
6. Asset checklist: enumerate every asset that must exist before render: stock clips (Pexels), AI-generated frames, AI-generated clips, voiceover lines, music track, captions.
7. Reference frames (optional, on request or when the product or aesthetic is unfamiliar): after approval, generate one image per beat in parallel, all calls in one tool block.
8. Save `./video-out/<slug>/storyboard.md` and `./video-out/<slug>/asset-checklist.md`. When the user cannot be asked, generate frames only if the brief asked for them.

### Reference frames

1. Match the storyboard's aspect ratio in every image request (9:16, 1:1, 16:9, 4:5). Frames that will become generated clips use the clip's ratio, since image-to-video animates the frame as given.
2. One image per beat, requested as png (the tool defaults to webp). Filename `frames/beat-NN.png`. Files land in `./image-out/`; list those paths in the storyboard. Pass earlier frames as references with character consistency on when a character recurs.
3. Prompt template (plain language; no Midjourney-style `--flags`):
   ```
   <subject>, <framing>, <motion suggestion as static composition>,
   <lighting>, <style — photorealistic / 3D / illustrated / etc.>
   ```
4. Save the prompt and seed beside each frame in `asset-checklist.md` so the prompt can be re-run for variants.

### Guards

- Don't generate frames before the beat list is approved.
- Don't mix aspect ratios across beats; pick one and hold it.
- Don't place critical text in a platform's UI bands (outside the safe zone).
- The asset checklist is the source of truth: no asset is "remembered" outside it.
- Flag anything AI-generated in each beat's generation source, for the disclosure step at publish.
- Save outputs to `./video-out/<slug>/` only.

## Output format

Save to `./video-out/<slug>/storyboard.md`:

```markdown
# Storyboard — <product>, <platform>, <length>

**Aspect:** <9:16 | 1:1 | 16:9 | 4:5> · **fps:** <30 | 60> · **Length:** <Xs> · **Beats:** <N>

## Beats

### Beat 01 — Fit question · 0:00–0:01.5 · Hook
- Framing: overhead close-up.
- Subject: rigid lunchbox at the bag opening.
- Camera: short push-in toward the rim.
- On-screen text: `Will it fit?` — upper third, clear of the bag opening.
- Voiceover: “Will it fit?”
- Transition out: hard cut to the tape across the rim.
- Audio cue: duck the bed under the question.
- Reference frame: `frames/beat-01.png` if approved and generated; otherwise TBD.
- Generation source: live-action shot; record the reference source separately if generated.

### Beat 02 — Measure the opening · 0:01.5–0:04 · Test condition
- Framing / subject: macro on the tape across the inner rim of the bag.
- Camera: static; hold the scale readable before the cut.
- On-screen text: `Opening, not exterior` — upper third, clear of tape and captions.
- Voiceover: “Measure the opening, not outside.”
- Transition out: hard cut to the overhead packing attempt on the action.
- Audio cue: duck any bed under the line; no SFX over the measurement.
- Reference frame: TBD if requested. Generation source: live-action.

### Beat 03 — Packing attempt · 0:04–0:08 · Demonstration
- Static medium overhead on box insertion and zip attempt, bottle visible in the side pocket. Overlay: `Bottle in side pocket` in the upper third. VO: “Try it with the bottle in.” Cut on the zip pull to the comparison; keep the real handling sound below VO.

### Beat 04 — Hold the observed zip result · 0:08–0:12 · Payoff
- Side close-up on the actual zip attempts; match-cut at the same zipper position to compare bottle placements. Overlay: `Try bottle inside if it catches` in the upper third. VO: “If it catches, try the bottle inside.” Hold the result with the original zip sound. End here unless the brief calls for the ad CTA.

### Beat 05 — Hold on the size guide · 0:12–0:16 · CTA (illustrative ad ending only)
- Static screen insert on the approved size guide. Center `Size guide` clear of captions; VO: “Check the size guide.” Hold the CTA and end without another cutaway.

## Music brief

- Genre: <e.g. minimal techno | lo-fi hip-hop | cinematic riser>
- BPM: <range>
- Energy curve: <flat | rises into offer | drops at hook then rises>
- Mix: try ducking the bed by 8 dB under VO; listen back for clear speech and meaningful sounds. Bring the bed back only where it helps.
- Track sources, in order of preference: ElevenLabs Music → curated stock library

## Sound design layer

| t | SFX | Reason |
|---|---|---|
| 0:01.5 | none | Keep the measurement line clear on the cut. |
| 0:04–0:12 | original handling and zip sounds | Let viewers hear the actual attempts; caption if meaningful. |
| 0:12 | optional UI click on ad cut | Mark the size-guide reveal only if it doesn't mask the CTA. |

## Asset checklist

| ID | Beat | Type | Source | Status |
|---|---|---|---|---|
| F01 | 01 | optional reference still | approved generation or supplied frame | TBD |
| C01 | 01–04 | clips | live-action packing test | TODO |
| V01 | 01–04 (+05 for ad) | voiceover | approved recording | TODO |
| M01 | full | optional music | approved track | TBD |
| S01 | 03–04 | production sound | original handling and zip audio | TODO |
| T01 | 01–04 (+05 for ad) | captions | sync to final audio | TODO |
| C05 | 05 (ad only) | screen insert | approved size-guide capture | TBD |
```

Save the asset checklist as a standalone file too: `./video-out/<slug>/asset-checklist.md` (same table, expanded with prompts and seeds for each generated asset).

## Checklist

- [ ] Script read, or the brief confirmed.
- [ ] Opening orients the viewer; beat times cover the approved runtime without gaps or padding and leave time to read and understand each step or story turn.
- [ ] One aspect ratio across all beats; text inside the safe zone; synchronized captions planned for meaningful audio in social shorts unless the brief says otherwise.
- [ ] Beat list approved before any frame generation.
- [ ] Music brief and sound design layer complete when applicable; asset checklist complete and AI-generated sources flagged.
- [ ] `storyboard.md` and `asset-checklist.md` saved.
