# HyperFrames command reference

Version pinned: 0.10.1 (newest on npm on 2026-11-30). Every command below was run with that version unless it says "docs only", which means quoted from the HyperFrames docs page named and not run here. Run `npx hyperframes@0.10.1 <command> --help` for the full flag list.

## Setup and checks

| Command | Result |
|---|---|
| `npx hyperframes@0.10.1 doctor` | Lists Node.js, ffmpeg, Chrome, Docker and optional tools. Optional local voice (Kokoro) and music (MusicGen) show as not installed; that does not block rendering. |
| `npx hyperframes@0.10.1 init <dir> --resolution portrait --non-interactive --skip-skills --skip-transcribe` | New project. Presets: `landscape` 1920x1080, `portrait` 1080x1920, `square` 1080x1080, the `-4k` and `-1440p` variants. |
| `npx hyperframes@0.10.1 lint [dir]` | Structure and determinism rules. `--json` for machine output. |
| `npx hyperframes@0.10.1 check [dir]` | One browser pass: lint, runtime, layout, motion, contrast, craft (frame 0, reading time), audio. `--safe-zone tiktok\|reels\|shorts\|standard\|off`, `--at 1.5,4`, `--strict` fails on warnings. |
| `npx hyperframes@0.10.1 snapshot --at 0.5,2,6 --output snaps` | PNG at each time plus the last frame and `contact-sheet.jpg`. `--frames N` spaces N frames evenly instead. |

## Render

| Goal | Command |
|---|---|
| Master MP4 | `render --output out/master.mp4` (default quality `looks`, CRF 16, 30 fps unless the root has `data-fps`) |
| Review draft | `render --quality draft --output out/draft.mp4` |
| Looping GIF | `render --format gif --fps 15 --gif-loop 0 --output out/loop.gif` (no audio, 30 fps at most) |
| Transparent WebM | `render --format webm --output out/overlay.webm` |
| Transparent ProRes MOV | `render --format mov --output out/overlay.mov` |
| Other fps | `render --fps 60` (from `render --help`, not run; rational values such as `30000/1001` are listed there) |
| Part of the film | `render --start 2 --end 5` (from `render --help`, not run) |
| 4K from the same composition | `render --resolution 4k` (docs only, `guides/4k-rendering.md`; same aspect ratio, integer multiple) |
| Sparse keyframes and capped bitrate | `render --keyframe-interval 2 --max-bitrate 8M` (docs only, `guides/rendering.md`) |
| Pinned environment | `render --docker --output out/master.mp4` (docs only, `concepts/determinism.md`) |
| PNG frames with alpha | `render --format png-sequence --output frames` (docs only) |

All commands are prefixed `npx hyperframes@0.10.1`. A render continues past lint errors unless `--strict` is given. Measured here on an Apple M5: the 8 s, 1080x1920 stat reveal rendered in about 6 s with 289 KB output.

## Probed output

MP4 of the 8 s stat reveal: `codec_name=h264`, `profile=High`, `pix_fmt=yuv420p`, 1080x1920, `r_frame_rate=30/1`, `duration=8.000000`, `color_space/primaries/transfer=bt709`, `color_range=tv`, atom order `ftyp moov free mdat` (index at the front). With a 48 kHz WAV on an `<audio>` element the file gained an AAC-LC 48 kHz stereo track at about 192 kb/s. GIF: 15 fps, same size. WebM: VP9, `pix_fmt=yuv420p` with tag `ALPHA_MODE=1` (alpha is out of band, so `pix_fmt` alone does not show it). MOV: ProRes, `yuva444p12le`.

## Transparent overlay

Leave `html`, `body` and the root without a background, or it renders as visible pixels (`guides/rendering.md`). Render WebM or MOV, then composite over footage. The WebM needs the alpha-aware decoder named before the input:

```bash
ffmpeg -i footage.mp4 -c:v libvpx-vp9 -i overlay.webm \
  -filter_complex "[0:v][1:v]overlay=0:0:format=auto,format=yuv420p[v]" -map "[v]" \
  -c:v libx264 -preset slow -crf 18 -profile:v high -pix_fmt yuv420p \
  -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv \
  -movflags +faststart composited.mp4
```

For the MOV, drop `-c:v libvpx-vp9`. Both composites were run and the lower third showed over the footage in an extracted frame. Change `overlay=0:0` to move the overlay. Inspect alpha on its own with `ffmpeg -c:v libvpx-vp9 -i overlay.webm -frames:v 1 -pix_fmt rgba alpha.png` (from `guides/rendering.md`).

## Delivery re-encode

Run on the rendered MP4 when a platform needs a closed GOP of half the frame rate and 2 B-frames (YouTube's published spec; run here on a file with audio, result: H.264 High, yuv420p, BT.709, AAC-LC 48 kHz, 8.0 s):

```bash
ffmpeg -i out/master.mp4 -c:v libx264 -preset slow -crf 16 -profile:v high -pix_fmt yuv420p \
  -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv \
  -g 15 -bf 2 -movflags +faststart -c:a aac -b:a 192k -ar 48000 out/delivery.mp4
```

`-g 15` is half of 30 fps; change it with the frame rate. YouTube lists 8 Mbps as the 1080p bitrate for SDR uploads; check the current page before relying on it.

## Audio

Browser capture has no sound; the renderer mixes `<audio>` and `<video>` elements from their attributes. Run here: `<audio id="music" src="assets/tone.wav" data-start="0" data-duration="8" data-volume="0.3"></audio>` inside the root, which produced the AAC track above. Every `<audio>` needs an `id` or it is left out of the mix. From `guides/voice-and-audio.md` (docs only): `loop` repeats a short track inside its slot; `data-media-start` trims into the source; `npx hyperframes transcribe <file>` transcribes locally. HeyGen voices and music need a HeyGen account; Kokoro voice and local music generation are optional installs.

## Common faults

| Symptom | Cause and fix |
|---|---|
| Every render takes about 45 s longer | No timeline registered, or the registry key differs from `data-composition-id`. Register `window.__timelines["<id>"]`, or add `data-no-timeline` to a still composition (`help.md`). |
| A timed element is always visible | Missing `class="clip"` (`help.md`). |
| Animation is static | Timeline not paused, or registered under the wrong id (`help.md`). |
| Video freezes while its box animates | Do not animate `width`, `height`, `top`, `left` on a `<video>`; animate a wrapper (`help.md`). |
| Frame count or length is wrong | The root `data-duration` is the render length; overrun is cut (HyperFrames skill contract). |
| `multiple_root_compositions` lint error | A second HTML file with a `data-composition-id` sits beside `index.html`; move or delete it. |
