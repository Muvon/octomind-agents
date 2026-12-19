# Open Graph card layouts

Two worked layouts for a website link preview, both 1200x630 (1.91:1), one HTML file per layout plus the sibling SVG assets:

| File | Lead | Use it when |
|------|------|-------------|
| `og-card-headline.html` | The claim, set large | The claim is the differentiator, or the product is unrecognisable in a screenshot |
| `og-card-product.html` | A light product window bleeding off the right and bottom | The interface is the proof: a dashboard, editor, map or timeline |

They carry the same fictional product ("Corvid") and the same claim, so a side-by-side render compares artwork, not copy.

## Assets and licence

Everything here is original, written for this skill, and licensed under the repository's Apache-2.0 licence. Nothing is fetched at render time: no web fonts, no remote images, no scripts.

| File | What it is | Replace with |
|------|------------|--------------|
| `og-card-mark.svg` | Placeholder square mark, 64x64, transparent | The brand's square SVG, 256x256 or larger, without the wordmark |
| `og-card-product-ui.svg` | Placeholder app screenshot drawn in SVG, 1280x800 | A real 2x capture, 16:10 (1600x1000 or larger), saved beside the layout and referenced from its `<img src>` |

The example brand, its copy and the people in the screenshot are invented. Do not ship a capture with customer names, emails or other personal data.

## Replace the content

1. Colours and type scale: the `:root` custom properties at the top of each file.
2. Copy: the `<h1>`, the `.sub` line and the `.site` URL in the footer.
3. Mark: overwrite `og-card-mark.svg` (keep the file name) or change the `<img src>` and its width and height.
4. Screenshot: replace `og-card-product-ui.svg` with a capture of the same 16:10 shape, or change the `<img src>` to the new file and keep the frame's 56% width. A 16:10 image is cropped by nothing; another shape is cropped by the frame's edges, which is intended for a bleed.
5. Delete the layout you do not ship, and the screenshot if the layout has none.

Both layouts keep all text and the mark inside the 6vmin margin and the 2:1 band; the screenshot is the only element allowed off-canvas.

## Render

```bash
html-render shot og-card-headline.html -o out --scale 1 --size 1200x630 --size 600x315
html-render shot og-card-product.html  -o out --scale 1 --size 1200x630 --size 600x315
html-render shot og-card-headline.html -o out/guides --scale 1 --size 1200x630 --style '.crop-guide{display:block}'
```

`600x315` is the feed check: the layouts size type in `vmin`, so that render is the 1200x630 card at half size. `--style` reveals the crop guide: green is the centre 630x630 square, blue the 2:1 band an X large card shows.
