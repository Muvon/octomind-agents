---
name: html-graphics
title: "HTML to Image: Ad Creatives and Link Preview Cards"
description: "Write ad creatives, Open Graph link-preview cards and framed screenshots as HTML, then render PNG or JPEG at every ad size with layout checks. Use for ads."
license: Apache-2.0
compatibility: "Requires: Node.js 18+ and Playwright's Chromium (the installer adds both) and the html-render command on PATH. Web access for platform size pages. macOS/Linux."
capabilities: shell html-render
rules:
  - match((?i)\b(make|design|create|build|produce)\b.{0,30}\b(ad\s+creatives?|display\s+ads?|ad\s+images?|image\s+ads?|carousel\s+ads?|ad\s+carousels?)\b)
  - match((?i)\b(make|design|create|build|export|render)\b.{0,30}\b(social\s+card|og\s+image|link[\s-]preview\s+image|open\s+graph\s+image)\b)
  - match((?i)\b(render|export|screenshot)\b.{0,40}\bhtml\b.{0,40}\b(png|jpe?g|images?|sizes)\b)
  - match((?i)\b(frame|mock\s*up|put)\b.{0,30}\bscreenshots?\b.{0,40}\b(browser|frame|shadow|background)\b)
  - semantic(make an ad creative in every placement size, 0.72)
  - semantic(render this html to png at stories and feed sizes, 0.72)
  - semantic(make a link preview image for our blog post, 0.72)
---

## Overview

This skill delivers finished marketing image files: ad creatives, ad carousel slides, framed product screenshots and link-preview images. Each one is written as an HTML page, rendered to PNG at every placement size in headless Chromium, and checked by the `html-render` command for clipped text, overlaps, missing fonts and low contrast. The deliverable is the PNG files plus the HTML source they came from.

It does not cover images and carousels for organic social posts, logos and brand kits, video thumbnails, or slide decks.

## Mental model

- HTML and CSS are the design medium because the browser wraps text, loads fonts and lays out a grid. SVG `<text>` does not wrap, so a model has to guess line breaks and widths. A renderer that is not a browser, such as resvg, draws a static subset of SVG and none of the HTML and CSS around it. Put SVG inline for logos, icons and charts, and let HTML lay out everything around it.
- A model writing layout code cannot see the result. The loop is: render, read the check output, open every PNG and look at it. A clean check report is not a finished design: the checks do not judge hierarchy, balance or taste.
- Text in an image is set as HTML text, never drawn by an image model: generated lettering cannot be edited, checked against the copy, or set in the brand font. Generated images are for pictures without text only.

## Rules

### Method

1. List the placements and take each size from the platform's own page. Record the page and the date next to the size.
2. Write the copy before the layout: headline, one supporting line, call to action. Take character limits and truncation from the platform's ad or social skill when one is loaded, otherwise from the platform's own page.
3. Build one HTML template. Keep copy and brand colours in CSS custom properties at the top. Size type in `vmin` (1% of the shorter side of the viewport) so it scales with the canvas. Adjust per aspect ratio with media queries on `aspect-ratio` or with container queries.
4. Load fonts from local files through `@font-face`. Use a font whose licence allows this use, and ship the font file next to the HTML.
5. Render every size in one `html-render shot` call. Fix every ERROR. Read every WARN and decide: fix it or keep it on purpose.
6. Open every PNG and look at it. Check the headline reads at phone size, the call to action is visible, and nothing sits where the platform overlays its own interface.
7. Export carousels from one HTML file with `--each`: one element per slide, one file per element.
8. Deliver the PNGs and the HTML source. Say which findings you kept and why.

### Design defaults

These are starting points for a layout, not measured rules. Change one when the brand or the brief gives a reason.

| Decision | Default |
|----------|---------|
| Message | One claim per image. A second idea is a second image or the next slide. |
| Reading order | Headline, one supporting line, call to action. The headline is the largest text by a clear step, not by a few pixels. |
| Feed size | People see the image much smaller on a phone. Shrink the PNG to about 400 px wide and read it: what is unreadable there is cut or enlarged. |
| Margins | The same margin on every side, at least 6vmin, and nothing but the background inside it. |
| Type | At most two font families; weight and size carry the hierarchy. |
| Colour | One accent colour on neutrals; body text at 4.5:1 contrast or better, large text at 3:1 (WCAG). |
| Carousel | The first slide makes sense alone and says why to swipe; every slide keeps the same grid, margins and type; the last slide is the one worth saving. |
| Variants | Change one thing per variant (headline, image or colour), so a test result can be read. |
### Placement sizes

Sizes below were read from each platform's page on 2026-11-30. Re-check before a paid campaign: platforms change sizes and add limits.

| Placement | Size and ratio | Source |
|-----------|----------------|--------|
| Facebook feed image ad | 1440x1800 recommended, minimum 600x750, 4:5 | facebook.com/business/ads-guide/image/facebook-feed/traffic |
| Instagram feed carousel | at least 1080x1080, images 4:5, 2 to 10 cards | facebook.com/business/ads-guide/carousel/instagram-feed |
| LinkedIn single image ad | 1200x628, 1200x1200, or 720x900 (mobile only); 5 MB limit | linkedin.com/help/lms/answer/a426534 |
| Pinterest image pin | 1000x1500, 2:3 | help.pinterest.com/en/business/article/pinterest-product-specs |
| Link preview (Open Graph) | 1200x630, 1.91:1; minimum 200x200 | developers.facebook.com/docs/sharing/webmasters/images |
| Instagram Stories | 9:16 recommended | developers.secure.facebook.com/documentation/ads-commerce/instagram/ads-api/reference/media-requirements |
| Instagram Reels ad | 9:16 recommended | facebook.com/business/ads/facebook-instagram-reels-ads |

For Stories and Reels the pages read did not give pixel sizes or safe-zone margins (the areas the app covers with its own interface). Open Meta's placement page and its templates for those numbers. Sizes for X, TikTok and YouTube were not confirmed here: read the platform's page.

### Framed product screenshots

1. A public page: capture it with `html-render shot <url> -o <dir> --size WxH --style '<css>'`. The CSS hides cookie banners and blurs personal data, for example `--style '#cookie{display:none} .email{filter:blur(8px)}'`. Scale 2 is the default.
2. A page behind a login is not captured by this command. Ask the user for a screenshot taken at 2x, and mask personal data in it before framing.
3. Build a second HTML page with the capture as an `<img>` inside a CSS frame: a browser bar, rounded corners, a shadow and a background. Render that page at the placement size.

### Website Open Graph cards

The card a website shows when its URL is shared is the page's `og:image`: 1200x630 (1.91:1), PNG or JPEG. Two editable layouts ship with this skill. Both are 1200x630, use no web fonts and fetch nothing, so they render offline and inside a sandbox.

| Layout | What leads | Use it when |
|--------|-----------|-------------|
| `assets/og-card-headline.html` | One claim, set large over a dark field | The claim is the differentiator, or the product would not be recognised from a screenshot out of context |
| `assets/og-card-product.html` | A light product window bleeding off the right and bottom edges | The interface is the proof: a dashboard, editor, map or timeline |

Both use the same fictional brand and claim, so a side-by-side render compares artwork, not copy: run them as one A/B pair and change nothing else between them. Edit the text in the markup, the colours in `:root`, the mark in `og-card-mark.svg`, and in the product layout the screenshot in `og-card-product-ui.svg`. The files are listed under Skill Resources with absolute paths; copy the two layouts and both SVGs into `graphics-out/og-ab/src/` before editing. They are original and Apache-2.0; `assets/og-card-notes.md` records that and the replacement steps.

- Headline: two or three lines, at 12.4vmin in the headline layout or 6.6vmin in the product layout's 40% text column. Both examples are deliberately long: shorten the copy rather than shrink the type.
- Supporting line: one sentence, at most two lines. The footer carries the domain and one short qualifier, not a call to action.
- Keep every element that must be read at least 6vmin from the edge. Art may bleed; text may not.
- Change one thing per variant. Copy, artwork and colour are three separate tests.

Crops:

| Surface | What is shown | What must survive |
|---------|---------------|-------------------|
| Facebook Feed, LinkedIn | Start with a 1.91:1 composition; verify the actual placement | The whole card, inside the 6vmin margin |
| X `summary_large_image` | 2:1: a 1200x630 card loses about 15 px at top and bottom | The brand row and the footer, which sit inside the 2:1 band |
| X `summary`, chat thumbnails | A small square or near-square crop of the centre | Nothing readable: put the card's meaning in the artwork, and prefer `summary_large_image` |

`.crop-guide` in both files draws those bounds: green is the centre 630x630 square, blue the 2:1 band. Reveal it with `--style '.crop-guide{display:block}'`, render, and move anything readable that falls outside the blue frame. Platform crops and caches change: re-check the live unfurl in each platform's debugger after publishing.

Render at the upload size and at feed size, from the copied files:

```bash
mkdir -p graphics-out/og-ab/src
html-render shot graphics-out/og-ab/src/og-card-headline.html -o graphics-out/og-ab --scale 1 --size 1200x630 --size 600x315
html-render shot graphics-out/og-ab/src/og-card-product.html  -o graphics-out/og-ab --scale 1 --size 1200x630 --size 600x315
html-render shot graphics-out/og-ab/src/og-card-headline.html -o graphics-out/og-ab/guides --scale 1 --size 1200x630 \
  --style '.crop-guide{display:block}'
```

`--scale 1` makes the exported PNG dimensions match the CSS viewport and the declared metadata. `600x315` is the feed check: type is sized in `vmin`, so this render is the 1200x630 card at half size. Open both feed renders at 100% and decide then; a headline that needs enlarging at 600 wide is too long. Upload the 1200x630 PNG and point the page at it with an absolute URL:

```html
<meta property="og:image" content="https://example.com/og/corvid.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Corvid’s ‘Every decision, out of the chat log’ headline beside a table of decisions, owners and status.">
<meta name="twitter:card" content="summary_large_image">
```

### Checks and files

- ERROR lines block delivery. `clipped-text` and `off-canvas` mean text is cut off or outside the canvas. `broken-image` means a file path is wrong.
- WARN `font-fallback` means the browser is not using the font you named. Fix the `@font-face` path or pick an installed font.
- WARN `low-contrast` compares text with the solid colour painted behind it. It does not measure text over an image or gradient, or text with opacity below 1: look at those.
- WARN `clipped-text` also reports text cut on purpose with `text-overflow: ellipsis`; confirm that is intended.
- Without `--each`, the check compares text to the viewport. With `--each`, it compares text to its own slide.
- Put files under `./graphics-out/<slug>/`: HTML and assets in `src/`, PNGs beside it. Pass `-o ./graphics-out/<slug>`.

## Examples

Bad: a request for an ad in three sizes, answered with one 1080x1080 file and the text drawn by an image generator.

Bad: a 1200x630 card approved from its 1200 px render, with a headline that dies at 400 px and a screenshot showing a customer's email address.

Good: the same claim in both bundled Open Graph layouts, rendered at 600x315 and compared at 100%, with the crop guide checked, the placeholder mark replaced and the screenshot masked. One template, three renders, text as HTML:

```html
<!doctype html>
<style>
  @font-face { font-family: Brand; src: url(fonts/Brand-Bold.woff2); font-weight: 700; }
  :root { --bg: #10243e; --fg: #fff; --accent: #ffcf5c; }
  html, body { margin: 0; height: 100%; }
  body { background: var(--bg); color: var(--fg); font-family: Brand, sans-serif;
         display: flex; flex-direction: column; justify-content: center; gap: 4vmin; padding: 8vmin; }
  h1 { margin: 0; font-size: 9vmin; line-height: 1.05; }
  a { align-self: flex-start; background: var(--accent); color: var(--bg);
      font-size: 3.6vmin; font-weight: 700; padding: 1.2vmin 2.4vmin; border-radius: 1vmin; }
</style>
<h1>Ship campaigns in every size</h1>
<a>Start free</a>
```

```bash
html-render shot graphics-out/launch/src/ad.html -o graphics-out/launch \
  --size 1080x1080 --size 1080x1350 --size 1200x628
```

Carousel from one file, each slide a `<section class="slide">` of 1080x1350:

```bash
html-render shot graphics-out/tips/src/carousel.html -o graphics-out/tips --size 1080x1350 --each .slide
```

## Checklist

- [ ] Each size was read from the platform's page, with the date noted.
- [ ] Copy was written before layout and fits the platform's character limits.
- [ ] One template, brand colours and copy in custom properties, type in `vmin`.
- [ ] Fonts are local files with a licence that allows the use.
- [ ] One `html-render shot` call covered all sizes; every ERROR is fixed and every WARN was judged.
- [ ] Every PNG was opened and looked at.
- [ ] Text is HTML text; no image model drew words.
- [ ] Screenshots have personal data masked.
- [ ] PNGs and the HTML source are in `./graphics-out/<slug>/`.
- [ ] An Open Graph card was read at 600x315 and 400x210, not only at 1200 wide.
- [ ] The 2:1 crop was checked with `.crop-guide`; nothing readable sits outside it.
- [ ] The placeholder mark and screenshot were replaced, or kept on purpose with their licence known.

## Composition / References

- [WCAG contrast minimum](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html): the 4.5:1 and 3:1 thresholds.
- [Playwright screenshots](https://playwright.dev/docs/screenshots): scale, animations and element capture.
- [Open Graph protocol](https://ogp.me/): `og:image` tags for link previews.
- [Facebook sharing images](https://developers.facebook.com/docs/sharing/webmasters/images): 1.91:1 and the minimum sizes.
- [X Cards markup](https://developer.x.com/en/docs/x-for-websites/cards/overview/markup): card types and the 2:1 image.
- [LinkedIn Post Inspector](https://www.linkedin.com/post-inspector/): re-scrape a cached card.
- `html-render --help` lists every option.
