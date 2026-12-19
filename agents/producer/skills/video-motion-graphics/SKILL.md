---
name: video-motion-graphics
title: "Motion Graphics from HTML: Stats, Stings, Lower Thirds"
description: "Build motion graphics and cartoon shorts with HyperFrames: charts, logo stings, lower thirds, kinetic text; render HTML to MP4, GIF or transparent video."
license: Apache-2.0
compatibility: "Requires: Node.js 22.19+, ffmpeg, Chrome or Chromium (HyperFrames finds one), network access on the first render. Version pinned in every command. macOS/Linux/Windows."
capabilities: shell motion-graphics
rules:
  - match((?i)\banimat(e|ed|ing)\s+(a\s+|an\s+|the\s+|this\s+|my\s+|our\s+)?(bar\s+|line\s+|pie\s+|donut\s+)?(charts?|graphs?|stats?|statistics|numbers?|counters?|infographics?|kpis?)\b)
  - match((?i)\b(stat|number|metric|kpi)\s+reveals?\b|\bcount(s|ing)?[- ]?up\b.{0,40}\b(number|stat|counter|metric)\b)
  - match((?i)\b(logo|brand)\s+(sting(er)?s?|animation|reveal)\b|\banimate\s+(my|our|the|this)\s+logo\b)
  - match((?i)\blower[- ]thirds?\b|\bkinetic\s+(typography|type|titles?|text)\b|\banimated\s+(titles?|end\s*cards?|end\s*screens?)\b)
  - match((?i)\bmotion\s+graphics?\b|\bhyperframes?\b|\b(animate|turn|render|convert)\b.{0,40}\bhtml\b.{0,40}\b(video|mp4|gif|webm)\b)
  - match((?i)\bcartoon(\s+style)?[\s,]+(videos?|shorts?|clips?|reels?|animations?)\b|\b(videos?|shorts?|clips?|reels?)\b[^.]{0,60}\bcartoon\b|\bcartoon\b.{0,200}\bmp4\b)
  - match((?i)\b(build|built|make|made|code|coded|implement\w*|animate\w*)\b.{0,40}\b(in|with)\s+(the\s+)?(html|browser)\b.{0,120}(\bmp4\b|\bwebm\b|\b(save|export|render)\w*\b.{0,30}\bvideos?\b))
  - semantic(animate this number as a counting stat reveal for a vertical video, 0.72)
  - semantic(make an animated chart that draws itself and export it as a video clip, 0.72)
  - semantic(build a logo sting and a lower third I can lay over my footage, 0.72)
  - semantic(make a short cartoon video built in HTML and save it as an mp4, 0.72)
---

## Overview

This skill makes short motion graphics from plain HTML and CSS: a stat that counts up, an animated chart, a logo sting, a lower third, kinetic type, an end card, a looping social clip, a short cartoon scene with drawn characters. The renderer is HyperFrames (Apache-2.0, free to render locally, no account, no watermark). It writes MP4, WebM, GIF, ProRes MOV or a PNG sequence, including transparent overlays for real footage.

Pick it over Remotion when the piece is a graphic, not an app: HyperFrames compositions are one HTML file with no React and no per-seat licence. Use Remotion when the explainer needs React-based composition.

Not for this skill: cinematic generated footage, cutting or grading existing footage, full explainers with screen capture and voiceover, captions or thumbnails.

## Mental model

A frame-exact renderer does not play the page. For frame N it sets the time to N divided by fps, moves every animation to that time, captures one picture, and moves on. A slow frame costs wall time, never a dropped frame. So every visible value must be a function of timeline time, and anything that reads the real clock breaks it. From the HyperFrames determinism page, these break a render:

- `Date.now()`, `requestAnimationFrame`, `setTimeout`, `setInterval`.
- `Math.random()` without a seed.
- Fetching anything during the render; assets must load before frame 0.
- Changing fps, width or height after frame 0, or a composition with no end.

Timing lives in HTML attributes, motion in one paused GSAP timeline. Each timed element has `class="clip"`, `data-start` and `data-duration` in seconds; the root has `data-composition-id`, `data-width`, `data-height`, `data-duration`; the timeline is registered as `window.__timelines["<composition id>"]`, with the same id.

## Rules

### Method

1. Write a beat sheet before any code: one line per beat with start, duration, what enters, what leaves, and the one thing the viewer must read. Show it to the user when the brief is loose.
2. Create the project and install nothing else:
   `npx hyperframes@0.10.1 init video-out/<slug>/motion --resolution portrait --non-interactive --skip-skills --skip-transcribe`
   Presets: `portrait` 1080x1920, `landscape` 1920x1080, `square` 1080x1080 (`init --help`). It writes `index.html`, `hyperframes.json`, `package.json`, `meta.json` and notes for coding agents (`AGENTS.md`, `CLAUDE.md`). Keep exactly one root `index.html`: a second HTML file with a composition id is a lint error. Run every command below from the project folder (`cd video-out/<slug>/motion`), so snapshots and renders stay inside it.
3. Write `index.html` from the beat sheet (example below). Animate transforms and opacity on children of a clip, never the clip itself. Prefer `fromTo()`, which stays correct when the renderer seeks backwards. Give each tween an explicit start time.
4. Fonts: bundled names such as Inter and Poppins resolve, but the compiler fetches other weights from Google Fonts. For a brand look, put the font file in `assets/fonts/` and declare it with `@font-face` and a relative `url(...)`. An undeclared family can fall back to a default face and lint reports it.
5. Check: `npx hyperframes@0.10.1 lint`, then `npx hyperframes@0.10.1 check`. `check` also reports layout overflow, contrast, motion and social safe-zone problems. Fix errors; read each warning and keep only the ones that are intended. A render continues past lint errors unless you pass `--strict`.
6. Look before the full render: `npx hyperframes@0.10.1 snapshot --at 0.5,2,6 --output snaps`, then open the PNGs and the contact sheet and look at them. Check frame 0 (it becomes the thumbnail), the counted value at its end, and the last frame.
7. Render the master: `npx hyperframes@0.10.1 render --output out/master.mp4`. Use `--quality draft` while iterating. Details and every flag used here: the command reference.
8. Cuts: other sizes are separate compositions or `--resolution` presets of the same aspect ratio; GIF is `render --format gif --fps 15`; overlays are WebM or MOV (reference).
9. Verify the file: `ffprobe -v error -show_entries stream=codec_name,profile,pix_fmt,r_frame_rate,color_space:format=duration -of default=nw=1 out/master.mp4`.

### Motion defaults

Defaults to apply when the user gives no direction; a reference from the user wins. Items marked HF come from HyperFrames' own motion notes, measured on its launch films; the rest are working defaults without a source.

- Moves: an entrance takes 0.3 to 0.6 s on a long-tailed ease such as `power4.out` or `expo.out`; an exit is 40 to 50% shorter and accelerates (`power3.in`). HF.
- Overlap: start the next element when the previous is 30 to 50% done; stagger words 60 to 120 ms apart, list items 40 to 80 ms. HF.
- Number count-up: 1.5 to 2 s on `power2.out`, then hold the final value at least 2 s before anything covers it. Use `toLocaleString` for separators and a fixed font size so the width does not jump.
- Reading time: a line the viewer must read holds about 0.5 s plus 0.3 s per word; the last line at least 2 s (`check` warns `line_unread` below that). HF.
- Cards and lower thirds: fade in about 0.4 s, out about 0.35 s; a static card goes dead after about 8 s.
- Titles: 4 to 9% of frame height, one or two lines, one accent color, dead still once landed. HF.
- Loops: a social loop ends on the state it starts from, with no `repeat: -1` (HyperFrames' own contract bans it); build the loop inside the clip length and set the GIF to repeat (`--gif-loop 0`).
- Vertical safe zone on 1080x1920: keep text inside 120 to 888 px across and 288 to 1248 px down, the area TikTok, Reels and Shorts all leave clear (HyperFrames vertical-clip notes; `check --safe-zone tiktok|reels|shorts|standard`).
- Frame 0 shows the key text or image, not black.
- Frame use: centre the subject on the frame, with its middle 45 to 55% of the way down, not on the safe zone, whose middle sits at 40% and leaves the bottom third looking empty. Only text has to stay inside the safe zone; characters and scenery without text run below it to fill the frame. In every held frame the subject and its text span at least half the frame height. On a vertical cut, faces and anything that acts stay between 14% and 65% of the way down, clear of the bands the apps cover with their own controls; bodies, furniture and backgrounds may run past both. Characters that talk to each other sit as one group: no empty band taller than 15% of the frame between them and their bubbles.
- Readable text: every line the viewer must read, speech bubbles, cards and labels included, is 60 px or larger on 1080x1920 (3% of frame height) in a weight of 700 or more, and holds at most about 24 characters per line; titles keep 4 to 9%. Shrinking text to fit is the wrong fix: cut words or split the beat. A working default: one vendor guide puts captions at 60 to 75 px with 48 px as the floor, and no platform publishes a minimum. Scale one snapshot to 360 px wide, the width of a phone, and read it there.
- Captions and labels cover neither a character nor other text.

### Voice

Use the best voice the session has, in this order, and name the one you used in the report:

1. A voice service the session is signed in to.
2. No such service, or the brief says free or local: Kokoro, the local neural voice HyperFrames drives. Tested with HyperFrames 0.10.1; `kokoro-onnx` did not install on Python 3.15, so the environment pins 3.12:
   `uv venv --python 3.12 ~/.cache/hyperframes/voice-venv && uv pip install --python ~/.cache/hyperframes/voice-venv/bin/python kokoro-onnx soundfile` (once per machine)
   `HYPERFRAMES_PYTHON=~/.cache/hyperframes/voice-venv/bin/python npx hyperframes@0.10.1 tts "Day one. I got lost looking for the kitchen." -o assets/voice/l1.wav -v am_michael --json`
   It prints `durationSeconds`; `tts --list` shows the voices.
3. A system voice (`say`, espeak) is for timing drafts only, never in a delivered file. If neither 1 nor 2 works, deliver without voice and say so.

Render one file per spoken line, give each speaker one voice, and place each file as an `<audio>` clip at its line's start with the printed duration.

Check the voice by machine, since you can't hear it: run `npx hyperframes@0.10.1 transcribe` on each rendered line and compare the words with the script. A brand or product name the transcriber gets wrong is likely mispronounced: respell it for the voice (for example "un-same") and render the line again.

Master the final mix to about -14 LUFS integrated with a true peak at or below -1 dBTP, measured with `ffmpeg -i out.mp4 -af loudnorm=print_format=summary -f null -`. A working default: most guides give that figure for YouTube, which turns louder audio down and does not raise quieter audio; no official TikTok or Reels number was found.

### Captions in a composition

For social shorts, plan synchronized captions for speech and meaningful sounds by default unless the brief explicitly opts out. For other formats, add captions or subtitles when the brief asks. Build captions here as HTML clips in the composition. Burning them afterwards puts them on top of a layout that left no room for them.

- Caption lane: on 1080x1920 reserve 1040 to 1248 px down, inside the safe zone, before you lay out the scene. Nothing else enters the lane in any beat; other text stays in 288 to 1000. On other sizes the lane is the bottom fifth of the safe zone.
- One caption page per spoken phrase, at most 5 words, starting and ending with its words. Word times: `npx hyperframes@0.10.1 transcribe assets/voice/l1.wav --model small.en --json` returns `start` and `end` per word, relative to the file; add the clip's start. For a piece with no voice, take editorial text pages from the beat sheet and hold each for its reading time. Time meaningful sound captions to the sounds.
- A caption reproduces speech or identifies a meaningful sound. A title, speech bubble or other editorial overlay replaces a caption only if it covers the corresponding speech or sound completely and is synchronized to that audio. Do not duplicate text that meets both conditions.
- Take a snapshot at the middle of every caption page and look: the page sits in the lane and covers nothing.

### Delivery encode

HyperFrames 0.10.1 writes MP4 as H.264 High, yuv420p, 30 fps, BT.709 tags, limited range, with the `moov` atom before the media data, and AAC 48 kHz stereo when the composition has audio. That meets YouTube's published upload spec for those fields. For a platform cut, re-encode once with the recipe in the reference (`+faststart`, High profile, AAC 48 kHz). For Instagram and TikTok use 1080x1920, MP4, H.264, AAC and verify the remaining placement requirements.

### Limits

- HyperFrames is pre-1.0 and changes fast. Pin the exact version in every command and recheck with `npm view hyperframes version` before changing the pin.
- Headless WebGL falls back to software rendering where no GPU is reachable (for example WSL2), which is slower; compositions flagged `data-requires-webgpu` fail without a hardware adapter.
- Renders can differ by a pixel between machines (fonts, Chrome). `render --docker` pins Chromium, fonts and the encoder; it needs Docker.
- `init` writes a scaffold that loads GSAP from a CDN, so a render needs network access.
- The CLI sends anonymous usage data (command names, render timings) until `telemetry disable`; leave that setting to the user.
- A transparent WebM shows alpha only in browsers; video editors render it black. Use MOV for editors.

## Examples

### Example 1: counter on the real clock

Bad: the number follows the wall clock, so each frame the renderer asks for shows whatever time the machine had reached.

```js
const t0 = Date.now();
function tick() {
  const v = Math.min(128400, ((Date.now() - t0) / 1600) * 128400);
  numberEl.textContent = Math.round(v).toLocaleString("en-US");
  requestAnimationFrame(tick);
}
requestAnimationFrame(tick);
```

`lint` reports `non_deterministic_code` and `requestanimationframe_in_composition` as errors for this.

Good: the value is a tween on the paused timeline, so seeking to any time gives one answer.

```js
const counter = { value: 0 };
tl.fromTo(counter, { value: 0 },
  { value: 128400, duration: 1.6, ease: "power2.out",
    onUpdate: () => { numberEl.textContent = Math.round(counter.value).toLocaleString("en-US"); } }, 1.0);
```

### Example 2: minimal composition

A 1080x1920, 8 s stat reveal with an end card. Rendered and checked with HyperFrames 0.10.1: `lint` 0 errors, `check` no layout, motion or contrast issues; `lint` also gives two `nested_structure_needs_subcomposition` warnings, which are expected for a single-file piece.

```html
<!doctype html>
<html lang="en" data-resolution="portrait">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=1080, height=1920" />
  <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
  <style>
    * { margin: 0; padding: 0; box-sizing: border-box; }
    html, body { width: 1080px; height: 1920px; overflow: hidden; background: #0b1020; color: #fff; font-family: "Inter", sans-serif; font-weight: 900; }
    .beat { position: absolute; left: 120px; width: 768px; text-align: center; }
    #stat-beat { top: 560px; } #end-beat { top: 700px; }
    #label { font-size: 64px; } #number { font-size: 120px; color: #ffd23f; margin-top: 40px; }
    #cta { font-size: 84px; }
  </style>
</head>
<body>
  <div id="root" data-composition-id="main" data-start="0" data-duration="8" data-width="1080" data-height="1920">
    <div id="stat-beat" class="beat clip" data-start="0" data-duration="5.2" data-track-index="0">
      <div id="label">MONTHLY READERS</div><div id="number">0</div>
    </div>
    <div id="end-beat" class="beat clip" data-start="5.2" data-duration="2.8" data-track-index="0">
      <div id="cta">Follow for more</div>
    </div>
  </div>
  <script>
    const tl = gsap.timeline({ paused: true });
    const counter = { value: 0 };
    const numberEl = document.getElementById("number");
    tl.fromTo("#label", { opacity: 1, y: 40 }, { opacity: 1, y: 0, duration: 0.6, ease: "power4.out" }, 0);
    tl.fromTo("#number", { opacity: 0 }, { opacity: 1, duration: 0.2, ease: "none" }, 1.0);
    tl.fromTo(counter, { value: 0 }, { value: 128400, duration: 1.6, ease: "power2.out",
      onUpdate: () => { numberEl.textContent = Math.round(counter.value).toLocaleString("en-US"); } }, 1.0);
    tl.to("#stat-beat", { opacity: 0, duration: 0.25, ease: "power3.in" }, 4.9);
    tl.fromTo("#cta", { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.5, ease: "expo.out" }, 5.3);
    window.__timelines = window.__timelines || {};
    window.__timelines["main"] = tl;
  </script>
</body>
</html>
```

## Checklist

- [ ] Beat sheet written; each beat has a start, a duration and one thing to read.
- [ ] Project under `./video-out/<slug>/motion/`, one root `index.html`, version pinned in every command.
- [ ] No wall clock, no unseeded random, no `repeat: -1`, no fetch at render time; fonts declared from local files.
- [ ] `lint` has no errors; every `check` warning is fixed or deliberate.
- [ ] Snapshots opened and read: frame 0, the final counted value, the last frame, text inside the safe zone.
- [ ] One snapshot read at 360 px wide: the subject is centred on the frame, the bottom third is not empty, every line reads, captions cover nothing.
- [ ] Faces sit between 14% and 65% down; no empty band over 15% of the frame inside the scene.
- [ ] Every voice line transcribed and matched to the script, brand names included; final mix near -14 LUFS, true peak at or below -1 dBTP.
- [ ] Voice is a signed-in service or Kokoro, never a system voice. Captions follow the brief and social-short default above; check speech and sound sync, keep captions in their own lane, and read a snapshot of each page.
- [ ] Final number held 2 s or more; last line held 2 s or more.
- [ ] Master probed with `ffprobe` (codec, pixel format, fps, duration) and matches the delivery target.
- [ ] Overlay checked over a contrasting background, not a player that shows black behind alpha.
- [ ] Output paths and the pinned version reported to the user.

## Composition / References

- `references/commands.md` — render flags, transparent overlay onto footage, delivery re-encode, audio, 4K, tested command output.
- [HyperFrames docs](https://hyperframes.heygen.com): `guides/rendering.md`, `concepts/determinism.md`, `guides/gsap-animation.md`, `help.md`
- [HyperFrames repository](https://github.com/heygen-com/hyperframes) — its `skills/hyperframes/references/motion.md` holds the measured motion notes cited above.
- [YouTube recommended upload encoding](https://support.google.com/youtube/answer/1722171)
