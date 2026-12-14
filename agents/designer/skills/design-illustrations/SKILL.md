---
name: design-illustrations
title: "Editorial Illustration for Blog and Social Posts"
description: "Draw a wordless editorial illustration for a blog post, article or social post: pick one idea, draw hand-drawn SVG, export PNG, write alt text."
license: Apache-2.0
compatibility: "Requires: Node.js 18+ and Playwright's Chromium (the installer adds both) and the html-render command on PATH. Network access to load two pinned drawing libraries. macOS/Linux."
capabilities: shell html-render
rules:
  - match((?i)\b(make|design|create|draw|produce|paint|sketch|need|want)\b.{0,60}\b(illustrations?|artwork|drawings?|editorial\s+art|spot\s+art|cover\s+art)\b)
  - match((?i)\billustrate\b.{0,60}\b(posts?|articles?|blog|essays?|newsletters?|threads?|thoughts?|ideas?|story|stories)\b)
  - semantic(draw an illustration for my post, 0.72)
  - semantic(make a picture with no words that expresses this idea, 0.72)
  - semantic(illustrate this article with an original drawing, 0.72)
---

## Overview

This skill delivers a picture without words that carries the idea of a post, an article or a talk: an editorial or spot illustration. The picture is drawn as SVG inside an HTML page and rendered to PNG with the `html-render` command. A photo, a screenshot or a generated picture can be one layer of it. The deliverable is the PNG, the HTML source, the alt text, and the idea in one sentence with the two ideas that lost.

It does not cover cards made of words, charts, diagrams, logos, infographics or interface mockups.

## Mental model

- The idea is the work. Art directors judge the concept before the drawing: "neat, concise, clear, thoughtful concept. That comes first" (Majowski). Christoph Niemann's test for a finished piece is "do you get it?", not "is this good?".
- The picture does not repeat the text. Brian Rea, who art-directed the New York Times op-ed page: "I never try and repeat what the author describes". The picture tells a second, parallel story from the feeling in the text.
- Less in the picture gives more. Rea again: "the less I added in the images, the more emotional impact the pieces became."
- A model writes coordinates without seeing them. Numbers that look close as text can sit far apart on the canvas, so free-form paths come out wobbly, flat and misaligned. Quality comes from a few large shapes, lines drawn by a library, positions computed in code, and checking the render against a list of named defects.
- No study read shows that an illustration lifts a post. Illustration fits an idea, an opinion or a feeling that has no proof to show. When the author has a screenshot, a number or a photo, that is the stronger image.

## Rules

### Read the request

- A scene suggested in the request ("for example, a robot at a desk") is an example of the idea, not the specification. Take the idea from the text and run the steps below; use the suggested scene only if it wins, and never add it on top of another idea.
- A constraint in the request is binding: size, platforms, things that must not appear, a look to match.
- When the text has proof that could be shown instead, draw what was asked and say in the report that a screenshot, chart or photo would serve the post better, and why.

### Find the idea before drawing

1. Write one sentence: what the text claims, and what it feels like.
2. List five to eight keywords from the text. For each, write associations: objects, places, opposites, idioms, things with the same shape or motion.
3. Join two associations from different lists into one image. Write at least five candidates, one line each. This step is about quantity.
4. Cross out every candidate that only shows the nouns of the text, and every stock symbol used as the idea itself: lightbulb, globe, compass, handshake, puzzle piece, swoosh (from the designer Marian Bantjes's list of worn-out symbols), and for technology topics the stock robot, rocket, gears and conveyor belt. A stock symbol survives only with a twist that changes what it says.
5. A contrast (them and me, before and after) is shown inside one scene, as one thing that differs among the same. Two scenes stacked in one picture are two ideas.
6. Keep three candidates that differ in idea, not in styling. Pick one with these tests: a stranger gets it in about three seconds without reading the text; it has one focal point; it still works after every decorative object is removed.
7. Report the chosen idea and the two that lost, one line each.

### Draw it

1. Canvas: the size the request names. Otherwise 1080x1350 for LinkedIn, Instagram and Threads, and 1080x1080 when one file also goes to X or Bluesky. Keep what matters inside the centre square.
2. Palette: three roles and three or four colours. A ground colour sets the mood. A neutral draws lines and large shapes. One accent marks only the thing the idea turns on. Depth comes from tints and shades of these, not from new hues.
3. Shapes: at most about seven objects, and the focal subject takes a third of the canvas or more. A row of equal objects has no focal point.
4. Line: draw every outline with the rough.js library (`https://cdn.jsdelivr.net/npm/roughjs@4.6.6/bundled/rough.js`), with one seed, one outline width and roughness between 1 and 1.5. A thick object such as a pen or a lamp arm is one wide stroke with lower roughness. Draw handwriting and brush marks with perfect-freehand (`https://cdn.jsdelivr.net/npm/perfect-freehand@1.2.2/+esm`), which turns a list of points into a stroke of varying width. Build organic shapes from ellipses, polygons, arcs and short curves in groups that are moved and rotated as a whole. Do not hand-write long path data.
5. Positions that must meet are computed, not guessed: the end of a line and the pen that draws it, a hand and what it holds, a light and what it lights.
6. Light and depth: a gradient for a beam or a glow, a darker shade of the surface for a shadow.
7. People: hands and faces are where code drawing fails. Show a person by a simple hand, a back view, a silhouette, or an object that stands for them.
8. Grain: one `feTurbulence` noise layer over the whole canvas at low opacity takes the vector flatness away. Grain on one shape needs `feComposite` with `SourceAlpha` or the noise fills the shape's whole rectangle. Grain multiplies the PNG size (62 KB to 984 KB at 1080 px in this skill's own test), so check the file against the smallest platform limit and lower the opacity or export JPEG when it is over.
9. No letters, words, numbers or logos in the picture. Scribbles that stand for writing are loops, not letters.
10. Ready-made figure sets look like every other site that uses them. Use one only when the request asks for it, and read its licence first: Open Peeps is public domain (CC0); others restrict reuse.

### Layer a photo, screenshot or generated picture

- A supplied photo or screenshot can be the base: place it as an image under the SVG, turn it to one or two colours of the palette (grayscale plus a colour layer with a blend mode), and draw over it with the same line and accent as the rest.
- When the session can generate images, a generated picture can serve as a background or a single object. Describe a scene in sentences, not keywords: subject, action, composition, style, line and shading, the palette as named colours with hex values, and the empty area the drawing needs. Ask for no text. Change one thing per round, say what stays, and compare each result with the first reference, not the last output.
- Words never come from an image model. Anything that must be read is HTML text.
- A realistic generated picture that could pass for a photo needs the platform's AI label on Instagram and Facebook; clearly stylised art was reported exempt in December 2026. Read the platform's current rule before the user publishes.

### Review the render

1. Render at full size and at 360 px wide, in colour and once in grayscale (`--style 'html{filter:grayscale(1)}'`). Open every file and look at it.
2. Name each defect from this list: the idea does not read without the text; two things compete for the eye; two scenes share the canvas; parts that should touch do not meet, or overlap wrongly; something faces the wrong way; a shape is cut by the canvas edge without intent; the accent sits on more than the key thing; perfect rectangles and circles show through as primitives; the focal subject disappears at 360 px or in grayscale.
3. Fix only the named defects and render again. Redrawing without a named defect does not reliably improve a picture: in two 2026 studies, general models that iterated on their own render scored lower in one and inconsistently in the other.
4. If the idea still does not read after two rounds, the idea is the defect. Go back to the next candidate.

### Deliver

- Files go to `./graphics-out/<slug>/`: the PNG and `src/art.html`.
- Alt text: what the picture shows, then its point in one sentence. Do not start with "image of".
- Report the chosen idea, the two that lost, the file size, and what was not checked.

## Examples

Text: an author stopped auto-posting with an assistant and now writes only when there is a thought, while the assistant still helps.

Bad: a row of identical grey post cards under a stamp, and below it a hand drawing a card with a sun and a heart beside a robot. It draws the nouns of the text, shows two scenes with no focal point, uses the stock robot and conveyor belt, and is built from plain rectangles and circles.

Good: a desk lamp with one small eye lights an almost empty page, and a hand writes a single line. The assistant gives light and the person writes. One scene, one focal point, the accent only on the line and the sleeve.

The skeleton of that drawing shows the technique. The scene, palette and shapes of another picture come from its own idea, not from this one:

```html
<!doctype html><meta charset="utf-8">
<style>html,body{margin:0;background:#1b2233}svg{display:block;width:100vw;height:100vh}</style>
<svg id="s" viewBox="0 0 1080 1080" xmlns="http://www.w3.org/2000/svg">
  <defs><filter id="grain"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="2" seed="7"/>
    <feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .9 -.25"/></filter></defs>
  <rect width="1080" height="1080" fill="#1b2233"/>
  <g id="paper" transform="rotate(-5 560 790)"></g>
  <g id="front"></g>
  <rect width="1080" height="1080" filter="url(#grain)" opacity=".2"/>
</svg>
<script src="https://cdn.jsdelivr.net/npm/roughjs@4.6.6/bundled/rough.js"></script>
<script type="module">
import {getStroke} from 'https://cdn.jsdelivr.net/npm/perfect-freehand@1.2.2/+esm';
const INK = '#0e1320', CREAM = '#f4ead8', CORAL = '#ef5b45';
const rc = rough.svg(document.getElementById('s'));
const look = fill => ({seed: 11, roughness: 1.2, stroke: INK, strokeWidth: 6, fill, fillStyle: 'solid'});
const paper = document.getElementById('paper'), front = document.getElementById('front');
paper.appendChild(rc.rectangle(290, 590, 540, 400, look(CREAM)));
// One handwritten line: loops, not letters.
const points = Array.from({length: 141}, (_, i) => {
  const t = i / 140, a = t * Math.PI * 13;
  return [372 + 250 * t + 17 * Math.sin(a), 770 - 24 * Math.cos(a), 0.5];
});
const outline = getStroke(points, {size: 13, thinning: 0.55, simulatePressure: true});
const ink = document.createElementNS('http://www.w3.org/2000/svg', 'path');
ink.setAttribute('d', 'M' + outline.map(p => p.join(',')).join('L') + 'Z');
ink.setAttribute('fill', CORAL);
paper.appendChild(ink);
// The pen starts where the line ends: rotate the last point the way the paper is rotated.
const [x, y] = points.at(-1), r = -5 * Math.PI / 180;
const nibX = 560 + (x - 560) * Math.cos(r) - (y - 790) * Math.sin(r);
const nibY = 790 + (x - 560) * Math.sin(r) + (y - 790) * Math.cos(r);
front.appendChild(rc.line(nibX, nibY, nibX + 190, nibY - 220, {...look(), strokeWidth: 30, roughness: 0.6}));
</script>
```

```bash
html-render shot graphics-out/own-words/src/art.html -o graphics-out/own-words --size 1080x1080 --scale 1 --wait-ms 800
html-render shot graphics-out/own-words/src/art.html -o graphics-out/own-words/feed --size 360x360 --scale 1 --wait-ms 800
html-render shot graphics-out/own-words/src/art.html -o graphics-out/own-words/gray --size 360x360 --scale 1 --wait-ms 800 --style 'html{filter:grayscale(1)}'
```

Alt text for it: "A desk lamp with a small eye shines on an almost empty sheet of paper where a hand writes one line. The assistant gives the light; the words are the person's own."

## Checklist

- [ ] The idea is written in one sentence, and two other ideas were considered and reported.
- [ ] The picture does not just show the nouns of the text, and no stock symbol carries the idea without a twist.
- [ ] A suggested scene in the request was treated as an example; every stated constraint was kept.
- [ ] One scene and one focal point; about seven objects or fewer; the accent only on the key thing.
- [ ] Outlines come from the line library with one seed and one width; no long hand-written paths.
- [ ] Parts that must meet were placed by computation and do meet in the render.
- [ ] No letters, words, numbers or logos in the picture.
- [ ] The PNG was opened at full size, at 360 px and in grayscale, and every named defect was fixed.
- [ ] The file is under the smallest size limit of the platforms named.
- [ ] Alt text says what is shown and what it means.
- [ ] A generated or supplied layer has its licence, consent and AI-label questions answered or reported as open.

## Composition / References

- Concept: Christoph Niemann, [interview](https://www.thisiscolossal.com/2023/03/interview-christoph-niemann/); Brian Rea, [interview](https://blog.thenounproject.com/spotlight-interview-with-artist-and-illustrator-brian-rea/); Cat O'Neil on [visual metaphor](https://www.moo.com/blog/interviews/cat-oneil-illustrator-the-art-of-visual-metaphor); James Majowski, [interview](https://editorialillustration.wordpress.com/2010/10/12/james-majowski/); Marian Bantjes, [visual cliches](https://www.underconsideration.com/speakup/archives/002342.html); [thumbnail sketches](https://artprof.org/learn/fundamentals/brainstorming/thumbnail-sketches/). These are working illustrators' accounts, not measurements.
- Drawing: [rough.js](https://github.com/rough-stuff/rough); [perfect-freehand](https://github.com/steveruizok/perfect-freehand); [contained SVG grain](https://perfectvector.com/blog/svg-feturbulence-grain); [limited palettes](https://twotap.art/blog/limited-color-palettes-for-illustration/); [Open Peeps](https://www.openpeeps.com/).
- Models drawing SVG: [arXiv 2604.20730](https://arxiv.org/html/2604.20730v1) and [arXiv 2608.28678](https://arxiv.org/html/2608.28678) on feedback loops; Simon Willison on [models drawing with code](https://simonwillison.net/2025/Jun/6/six-months-in-llms/).
- Image models: prompting guides from [OpenAI](https://developers.openai.com/api/docs/guides/image-prompting), [Google](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana) and [Black Forest Labs](https://docs.bfl.ai/guides/prompting_summary); AI labels on Meta platforms, [TechCrunch, 2026-12-02](https://techcrunch.com/2026/12/02/instagram-cracks-down-on-undisclosed-realistic-ai-generated-content/).
- The seven-object limit, the one-third focal size, the advice on people and the grain file-size figure are working rules and one test of this skill, not findings.
- `html-render --help` lists every option and check.
