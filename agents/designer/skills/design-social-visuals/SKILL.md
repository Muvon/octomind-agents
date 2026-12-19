---
name: design-social-visuals
title: "Social Media Graphics: Carousels, Quote and Stat Cards"
description: "Design social media graphics as HTML, rendered to PNG: diagram, stat and quote cards, Instagram and LinkedIn carousels, with size limits and alt text."
license: Apache-2.0
compatibility: "Requires: Node.js 18+ and Playwright's Chromium (the installer adds both) and the html-render command on PATH. Web access for platform help pages. macOS/Linux."
capabilities: shell html-render
rules:
  - match((?i)\b(make|design|create|build|produce|render|draw|export|need|want)\b.{0,60}\b(images?|pics?|graphics?|visuals?|artwork|cards?|diagrams?|illustrations?|pictures?|png)\b.{0,60}\b(for|on|to\s+go\s+with|to\s+attach\s+to|to\s+accompany|alongside|i\s+can\s+post|we\s+can\s+post)\b.{0,40}\b(social(\s+media)?\s+posts?|social\s+media|tweets?|(x|twitter|linkedin|threads|bluesky|mastodon|instagram|facebook)\s+(posts?|threads?|carousels?)|posts?\b.{0,30}\b(x|twitter|linkedin|threads|bluesky|mastodon|instagram|facebook)|twitter|linkedin|bluesky|mastodon|instagram|facebook)\b)
  - match((?i)\b(make|design|create|build|produce|export|render|draw)\b.{0,40}\b((instagram|linkedin|threads|tiktok|facebook|social(\s+media)?)\s+(carousels?|graphics?|images?|visuals?)|post\s+(images?|graphics?|visuals?))\b)
  - match((?i)\b(make|design|create|build|produce|export|render|draw)\b.{0,30}\b(carousels?|stat\s+cards?|quote\s+(cards?|graphics?))\b.{0,60}\b(for|on)\s+(my\s+|our\s+|the\s+|a\s+)?(instagram|linkedin|threads|tiktok|facebook|twitter|x|bluesky|mastodon|social(\s+media)?|feed|posts?)\b)
  - semantic(design an instagram carousel I can post, 0.72)
  - semantic(turn this stat into a quote card for linkedin, 0.72)
  - semantic(make an image to go with my post on X, 0.72)
  - semantic(draw a simple diagram card that explains this idea for a social post, 0.72)
---

## Overview

This skill delivers the image that goes with an organic social post: a diagram card that explains one idea, a stat card, a quote card, a framed screenshot, or a carousel. It also decides when the post is better served by a photo, a chart, an illustration without words, or no image. Each image is an HTML page rendered to PNG with the `html-render` command, which also reports clipped text, overlapping text, missing fonts and low contrast. The deliverable is the PNG files, the HTML source, and the alt text for every image.

It does not cover paid ad creatives, link-preview cards for a website, logos and brand kits, long infographics, video thumbnails or slide decks.

## Mental model

- The picture carries one message that the post text cannot carry as well: a structure, a comparison, a number in context, or proof. A post that reads fine without a picture needs none.
- Proof beats decoration. A screenshot, the author's own chart or a real photo shows something; a picture added only to have one does not. In 12,988 LinkedIn creator posts, images were a larger share of the weakest half than of the top tenth, and the study's author reads a generic image as the mark of a low-effort post (Growtempo; the data did not record what each image showed, and other studies put image posts ahead, see the evidence below).
- Text is laid out by the browser, never placed by coordinates. The SVG specification says "SVG performs no automatic line breaking or word wrapping", so labels positioned by hand overflow their boxes and run into lines as soon as the wording or the font changes. HTML and CSS size every box from the real text.
- An image model does not draw the words: generated lettering cannot be checked against the copy or edited.
- A model cannot see its own layout. Render, read the check output, open every PNG and look at it.
- A card is an image of text. A reader who cannot see it gets only the alt text, so the alt text is part of the deliverable.

## Rules

### Pick the form

Go down the table in order: proof comes first, a picture made for the post comes last.

| The post has | Form |
|---|---|
| Proof that is on a screen | Framed screenshot, with personal data masked. Mark one point per image, with at most three kinds of mark (arrow, box, label) in one accent colour |
| A real moment, person or object the author photographed | That photo, cropped to the point. Do not replace it with a drawing |
| One number that matters | Stat card: the number, what it measures, the source and date |
| A series of numbers | Chart: the title states the finding, and the accent colour marks only the data that supports it |
| Someone's words | Quote card: the exact quote, the speaker, and their permission on record |
| How something works, A versus B, before and after | Diagram card: boxes and arrows for one idea |
| Steps, or four or more points that need room | Carousel, or a document (PDF) post on LinkedIn |
| An idea, an opinion or a feeling, with nothing to show | An illustration without words: one idea that is not a drawing of the post's nouns, one focal point, few colours. Or no image |
| Nothing a picture adds | No image. Say so. |

When the request names a form and another row fits the post better, make what was asked and say which row fits and why.

### Method

1. Get the approved post text, the platforms, and the one message of the image. Write that message as one sentence before any layout.
2. Pick the form from the table. Write the words on the image: a title that states the point, then only the labels the point needs.
3. Choose the canvas from the platform limits below. One file can serve several platforms when their limits allow it.
4. Build one HTML file. Colours and copy sit in CSS custom properties, type is sized in `vmin`, fonts are local files or installed fonts.
5. Render with `html-render shot`. Sizes are CSS pixels and the default scale 2 writes a file twice that size, which stays sharp on phone screens; pass `--scale 1` when a file-size limit needs the smaller file. Fix every ERROR. Read every WARN: an `overlap` warning on a diagram is a defect, not a style choice.
6. Render again at one third of the width (`--scale 1 --size 360x360` for a square) and read it. That is roughly the size in a phone feed. What cannot be read there is enlarged or cut.
7. Write the alt text for each image.
8. Deliver the PNGs, the HTML source and the alt text, and list what was not checked.

### Canvas and platform limits

These limits were read from each platform's own help or developer pages on 2026-12-06. Where a page gave no number the cell says so; re-read the page before relying on a number, and look at the post preview before publishing.

| Platform | Images per post | Stated size and format limits | Alt text limit |
|---|---|---|---|
| X | 4 | JPG, PNG, GIF or WEBP, 5 MB each. No recommended pixel size or ratio stated | 1000 characters |
| LinkedIn | 20 in a multi-photo post | 5 MB per photo on one help page, 100 MB on another. 1080 px wide recommended, at least 552x276. Ratio from 3:1 to 4:5 (width:height); anything outside is centre-cropped | Not stated |
| LinkedIn document post | One PDF, 300 pages, 100 MB | Every page the same size; a title is required; it cannot be edited after posting | Not stated |
| Threads | 2 to 20 in a carousel | JPEG or PNG, 8 MB, at least 320 px wide, ratio limit 10:1 | Not stated |
| Bluesky | 4 | 2,000,000 bytes each | 2000 characters |
| Mastodon | 4 (server default) | 16 MB, downscaled to 8.3 megapixels. A preview may crop the image; a focal point says what stays in view | 1500 characters (server default) |
| Instagram | 20 in a carousel | Every slide is cropped to the ratio of the first one | Not stated |
| Facebook | Not stated | 4 MB on one API page, 10 MB on another; keep a PNG under 1 MB or it may pixelate | Not stated |
| TikTok photo post | 35 | WebP or JPEG, 20 MB each, up to 1080p | Not stated |

The Threads, Instagram, Facebook and TikTok rows come from their publishing API pages, which the apps may not mirror exactly. None of the pages read gave the crop for two, three or four images in one post.

Starting canvases, as choices and not platform rules: 1080x1080 for one file posted to several platforms, 1080x1350 (4:5, the tallest ratio LinkedIn shows uncropped) when the image needs height. On LinkedIn, portrait images drew more engagement than square ones, and square more than landscape (AuthoredUp, 368,489 single-image posts: medians of 2.83%, 2.54% and 2.14%). How X and Bluesky crop a tall image in the feed was not confirmed, so keep what matters inside the centre square. For Mastodon, set the focal point on what must stay visible. Export PNG and check the file size against the smallest limit among the platforms named.

### Type, colour and contrast

- Sizes for a 1080 px wide canvas, derived from the text sizes in Apple's interface guidelines (11 pt minimum, 17 pt default body) for an image shown about 360 px wide: nothing under 33 px, labels and body text from 46 px, the title well above 72 px. These are derived floors, not a published rule for social images. On a square canvas that is 3.1vmin, 4.3vmin and above 6.7vmin.
- Contrast: text at 4.5:1 or better against its background; 3:1 is enough only for text that still counts as large at feed size (about 72 px on the canvas, or 56 px bold). Lines, arrows and box outlines that carry meaning need 3:1 against what is next to them (WCAG 2.2, 1.4.3 and 1.4.11).
- Colour is never the only cue (WCAG 1.4.1): a "bad" path is also labelled or drawn dashed, not just red.
- Three to five colours work best; past about eight, label directly instead of colouring (Wilke).
- The title says what point the image makes, not only its topic (Wilke; UK Government Analysis Function).
- Label each shape on or beside it. No legend.
- Group by distance first: a label sits closer to its own box than to anything else. Add a border only where distance does not make the group clear (Nielsen Norman Group).

### Diagram cards

1. One idea, at most about six boxes. More than that is a carousel or an infographic. A diagram for a post is a card built this way, not a technical diagram from a diagram language; an existing rendered diagram can sit inside the card as an image under an HTML title.
2. Lay the boxes out with CSS grid or flexbox. Each box is an HTML element whose text wraps inside it.
3. Give connectors their own grid tracks: a column or a row between boxes that holds only the arrow. A connector that has its own track cannot cross a label.
4. Draw each arrow as a small inline SVG inside its track, or as a CSS border. Never draw a line across the canvas by coordinates.
5. A label for a connector goes in the same track, above or below the arrow, as HTML text.
6. Show a missing or broken link with a dashed arrow and a label that says so in words.
7. Two cases to compare are two rows with the same columns, so the eye compares like with like.

### Carousels

- Build all slides in one HTML file, one element per slide, and export with `--each`. Every slide has the same size: Instagram crops all slides to the first one's ratio, and a LinkedIn document needs one page size.
- Slide 1 states the claim and makes sense alone. It tells the reader who the slides are for and what swiping gives them, in about a dozen words (practice, not measured). Slide 2 also works as an opening slide: Instagram's head said in 2024 that a carousel a person did not swipe may be shown again starting from the second slide (reported secondhand; current behaviour not confirmed).
- One point per slide, the same grid, margins and type on every slide, a slide number, and a last slide that sums up what to keep.
- Length: the best length is not settled. Two small studies found carousels of two or three slides did worst and seven to ten did best. Let the content decide and do not pad.
- For a LinkedIn document post, assemble the slide images into one PDF with a PDF tool that is installed. If none is, deliver the images as a multi-photo post and say so.

### Alt text

- The alt text carries the same words as the card, plus the point of the picture in one sentence (W3C WAI, images of text).
- A diagram gets two parts: a short description that names what it is, and the flow in words. If the second part does not fit the field, it goes in the post text (W3C WAI, complex images).
- Do not start with "image of". Include every number and label that matters. Stay within the platform's limit from the table.
- Write one alt text per slide of a carousel.

### What the evidence says

Vendor studies measure different things, so compare within a study, not across them.

- Instagram: carousels drew more engagement than single images (Buffer 2026: median 6.9% against 4.4%; Socialinsider, 67.5 million posts: 0.55% against 0.37% of followers in 2025).
- LinkedIn company pages: documents and multi-image posts led single images (Socialinsider, 2.45 million posts, 2025: 7.00%, 6.45% and 5.30%). On personal profiles single images matched documents on engagement (AuthoredUp, 3 million posts).
- X: text and image posts were close (Buffer: 3.56% and 3.40%), so an image earns its place only when it adds something. Against the same account's other posts, two or three images ran 7% higher and one image 7% lower (Playersells, 3 million posts; the source calls it a small effect). On Threads images drew more than text (4.55% against 2.79%).
- LinkedIn creators: sources disagree. Buffer and AuthoredUp put image posts ahead of text; Growtempo found text posts drew about twice the comments of image posts (medians of 21 and 10).
- No study read isolates the first slide. Advice on covers and hooks is practice, not measurement.

## Examples

Bad: a diagram written as one SVG with every label placed by x and y. A dashed arrow runs through a label, a second label overlaps the first, and the footer is cut off at the bottom edge.

Bad: a 1080 px card approved at full size whose 28 px captions cannot be read in the feed, posted with no alt text.

Good: a three-step diagram card. Boxes are grid cells, arrows have their own columns, and all text is HTML:

```html
<!doctype html>
<style>
  :root { --bg: #faf8f3; --ink: #1d1d1b; --accent: #2f6f5e; --muted: #5f5f5a; }
  html, body { margin: 0; height: 100%; }
  body { box-sizing: border-box; padding: 7vmin; background: var(--bg); color: var(--ink);
         font-family: system-ui, sans-serif; display: grid; grid-template-rows: auto 1fr auto; gap: 5vmin; }
  h1 { margin: 0; font-size: 8.5vmin; line-height: 1.05; }
  .flow { display: grid; grid-template-columns: 1fr 8vmin 1fr 8vmin 1fr; align-self: center; }
  .node { border: .5vmin solid var(--ink); border-radius: 1.6vmin; padding: 3vmin 2vmin;
          font-size: 4.4vmin; line-height: 1.2; text-align: center; display: grid; place-items: center; }
  .node.result { border-color: var(--accent); color: var(--accent); }
  .arrow { align-self: center; }
  .arrow svg { display: block; width: 100%; height: 3vmin; }
  footer { font-size: 3.2vmin; color: var(--muted); }
</style>
<h1>Close the terminal, keep the session</h1>
<div class="flow">
  <div class="node">Terminal client</div>
  <div class="arrow"><svg viewBox="0 0 80 30"><path d="M2 15H70M60 5l12 10-12 10" fill="none" stroke="currentColor" stroke-width="4"/></svg></div>
  <div class="node">Server keeps the loop</div>
  <div class="arrow"><svg viewBox="0 0 80 30"><path d="M2 15H70M60 5l12 10-12 10" fill="none" stroke="currentColor" stroke-width="4"/></svg></div>
  <div class="node result">Resume in the web app</div>
</div>
<footer>Source: project documentation, read 2026-12-06</footer>
```

```bash
html-render shot graphics-out/keep-session/src/card.html -o graphics-out/keep-session --size 1080x1080
html-render shot graphics-out/keep-session/src/card.html -o graphics-out/keep-session/feed --scale 1 --size 360x360
```

Alt text for it: "Diagram: Close the terminal, keep the session. The terminal client connects to a server that keeps the loop running, so the session can be resumed in the web app."

A carousel from one file, each slide a `<section class="slide">` of 1080x1350:

```bash
html-render shot graphics-out/tips/src/carousel.html -o graphics-out/tips --size 1080x1350 --each .slide
```

## Checklist

- [ ] The image has one message, and its title states it.
- [ ] The form matches the content, or the answer was "no image".
- [ ] All text is HTML text; no label was placed by coordinates and no image model drew words.
- [ ] Every connector of a diagram sits in its own track and crosses no text.
- [ ] No ERROR remains and no `overlap` warning was left in a diagram.
- [ ] The image was read at about 360 px wide; nothing on a 1080 px canvas is under 33 px.
- [ ] Text contrast is 4.5:1 or better; meaning never rests on colour alone.
- [ ] The canvas and file size fit every platform named, checked against the platform's page.
- [ ] Carousel slides share one size; slide 1 and slide 2 each make sense alone.
- [ ] Each image has alt text with the card's words, within the platform's limit.
- [ ] Numbers and quotes on the image match the source; a quote has its speaker's permission.
- [ ] PNGs, HTML source and alt text are in `./graphics-out/<slug>/`, and anything not checked is reported.

## Composition / References

- Platform limits: [X media best practices](https://docs.x.com/x-api/media/quickstart/best-practices) and [X media metadata](https://docs.x.com/x-api/media/metadata-create); LinkedIn [photos](https://www.linkedin.com/help/linkedin/answer/a527229), [media types](https://www.linkedin.com/help/linkedin/answer/a564109) and [documents](https://www.linkedin.com/help/linkedin/answer/a518909); [Threads posts](https://developers.facebook.com/documentation/threads/posts); [Bluesky image lexicon](https://raw.githubusercontent.com/bluesky-social/atproto/main/packages/api/lexicons/app/bsky/embed/images.json); [Mastodon posting](https://docs.joinmastodon.org/user/posting/); [Instagram content publishing](https://developers.facebook.com/documentation/instagram-platform/content-publishing/); [Facebook page photos](https://developers.facebook.com/docs/graph-api/reference/page/photos/); [TikTok photo post](https://developers.tiktok.com/docs/en/content-posting-api-reference-photo-post).
- Accessibility: W3C WAI images tutorial, [images of text](https://www.w3.org/WAI/tutorials/images/textual/) and [complex images](https://www.w3.org/WAI/tutorials/images/complex/); WCAG 2.2 [contrast minimum](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html), [non-text contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html) and [use of color](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html).
- Text size: [Apple typography](https://developer.apple.com/design/human-interface-guidelines/typography); [SVG 1.1 text](https://www.w3.org/TR/SVG11/text.html#TextElement).
- Design: Wilke, Fundamentals of Data Visualization, [titles](https://clauswilke.com/dataviz/figure-titles-captions.html), [direct labels](https://clauswilke.com/dataviz/redundant-coding.html) and [colour](https://clauswilke.com/dataviz/color-pitfalls.html); [UK Government Analysis Function charts guidance](https://analysisfunction.civilservice.gov.uk/policy-store/data-visualisation-charts/); Nielsen Norman Group on [proximity](https://www.nngroup.com/articles/gestalt-proximity/).
- Format evidence: [Buffer](https://buffer.com/resources/data-best-content-format-social-media/); Socialinsider [Instagram](https://www.socialinsider.io/social-media-benchmarks/instagram) and [LinkedIn](https://www.socialinsider.io/social-media-benchmarks/linkedin); [Metricool](https://metricool.com/press-release-instagram-study-2026/); [AuthoredUp](https://authoredup.com/blog/best-performing-content-on-linkedin); [Growtempo](https://www.growtempo.com/blog/linkedin-text-vs-image-posts); [Playersells](https://playersells.com/insights). Screenshot marks: [SavvyShot](https://savvyshot.app/blog/how-to-annotate-screenshots-without-clutter), a tool maker's practice guide.
- `html-render --help` lists every option and check.