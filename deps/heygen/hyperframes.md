# heygen/hyperframes

HyperFrames turns an HTML file into a video. A composition is plain HTML and CSS with `data-*` timing attributes and a paused GSAP timeline; the renderer sets the clock for each frame, captures it in headless Chrome, and encodes the frames with ffmpeg. The tap uses it for motion graphics: stat reveals, animated charts, logo stings, lower thirds, kinetic titles, and transparent overlays for real footage. It is Apache-2.0, local rendering needs no account and adds no watermark, and it needs Node.js 22.19 or newer plus ffmpeg. The tool is pre-1.0, so every command pins the exact version; the one verified here is 0.10.1. The CLI sends anonymous usage data (command names, render timings) until you run `npx hyperframes@0.10.1 telemetry disable`; it never sends project names or video content.

## Key Commands

| Command | Description |
|---------|-------------|
| `npx hyperframes@0.10.1 init <name> --resolution portrait --non-interactive --skip-skills --skip-transcribe` | Scaffold a project (`index.html`, `hyperframes.json`); `portrait` is 1080x1920 |
| `npx hyperframes@0.10.1 doctor` | Check Node.js, ffmpeg, Chrome and optional tools |
| `npx hyperframes@0.10.1 lint` | Check the project structure and `data-*` attributes |
| `npx hyperframes@0.10.1 check` | Open the project in a browser and report runtime, layout, motion, contrast and safe-zone problems |
| `npx hyperframes@0.10.1 snapshot --at 0.5,2,6 --output snaps` | Save PNG frames at exact times, plus a contact sheet |
| `npx hyperframes@0.10.1 render --output out/master.mp4` | Render MP4 (H.264, `looks` quality, CRF 16) |
| `npx hyperframes@0.10.1 render --quality draft --output out/draft.mp4` | Faster review render |
| `npx hyperframes@0.10.1 render --format webm --output out/overlay.webm` | Transparent VP9 WebM for browser playback |
| `npx hyperframes@0.10.1 render --format mov --output out/overlay.mov` | Transparent ProRes 4444 MOV for video editors |
| `npx hyperframes@0.10.1 render --format gif --fps 15 --output out/loop.gif` | Looping GIF, no audio, 30 fps at most |
| `npx hyperframes@0.10.1 render --docker --output out/master.mp4` | Same render in a pinned Chromium, font set and ffmpeg (needs Docker) |

## Common Usage

```bash
npx hyperframes@0.10.1 init video-out/demo/motion --resolution portrait --non-interactive --skip-skills --skip-transcribe
cd video-out/demo/motion
# write index.html and put font files under assets/fonts/, then:
npx hyperframes@0.10.1 lint
npx hyperframes@0.10.1 check
npx hyperframes@0.10.1 snapshot --at 0.5,2,6
npx hyperframes@0.10.1 render --output out/master.mp4
```

Composition rules: every timed element has `class="clip"`, `data-start` and `data-duration` in seconds; the root carries `data-composition-id`, `data-width`, `data-height` and `data-duration`; one paused GSAP timeline is registered as `window.__timelines["<composition id>"]`; nothing reads the wall clock.

The `init` scaffold loads GSAP from `cdn.jsdelivr.net`, so a render needs network access unless the script is vendored into the project.

## Links

- [HyperFrames docs](https://hyperframes.heygen.com)
- [Render from the command line](https://hyperframes.heygen.com/guides/rendering.md)
- [Deterministic rendering](https://hyperframes.heygen.com/concepts/determinism.md)
- [Troubleshooting](https://hyperframes.heygen.com/help.md)
- [Repository](https://github.com/heygen-com/hyperframes)
