---
name: document-export
title: "Markdown to PDF and DOCX: Submission-Ready Documents"
description: "Convert Markdown to PDF and DOCX that meets submission rules: reference styles, pandoc Typst, page and font checks. Use for .docx or .pdf deliverables."
license: Apache-2.0
compatibility: "Requires: python3, pandoc 3.1.2+, typst, and poppler-utils (pdftotext, pdfinfo, pdffonts). Optional: LibreOffice for DOCX page counts. macOS/Linux."
capabilities: shell documents
rules:
  - semantic(export this proposal to word and pdf)
  - semantic(the rfp requires 12 point times new roman and one inch margins)
  - match((?i)\b(export|convert|save|render|turn)\b[^.!?\n]{0,40}\b(pdf|docx|word)\b)
  - match((?i)\b(page\s+limit|font\s+size|\d+\s*(pt|point)\s+font|(one|1)[\s-]inch\s+margins?)\b) match((?i)\b(submission|rfp|proposal|manuscript|document|word|docx|pdf)\b)
---

## Overview

Deliver the requested DOCX, PDF or both from an editable Markdown source. The submission instructions decide compliance; a successful conversion only proves the converter wrote a file.

## Mental model

Word and PDF use different layout paths. The local `doc-export` CLI builds DOCX with Pandoc and a reference DOCX, and PDF with Pandoc's Typst engine. Shared flags express the intended settings, not identical pagination. The bundled `scripts/doc_export.py` is the source for the commands, defaults and checks below.

## Rules

### Capture the recipient's rules

Use the submission guide, template or portal for the actual font, point size, spacing, paper, margins, page-count exclusions, formats and filenames. Record what is specified versus chosen. For an unconstrained business draft the CLI defaults to Calibri 11 pt, 1.15 spacing, US Letter and 1-inch margins (`style_flags`); these are local defaults, not a business, legal or geographic standard. Use `--paper a4` or other overrides when appropriate. Request only the formats needed; keep one editable source so corrections carry into each.

### Write once, export for each target

- Use semantic headings, pipe tables, footnotes such as `[^1]`, YAML title metadata and images such as `![Process overview](figures/process.png){width=80%}`. “Pandoc’s Markdown” in the Pandoc User’s Guide documents the syntax, not a guarantee of identical appearance. Use `--resource-path` for alternate image directories; use `--toc` and `--numbered` when the submission calls for them (`common_pandoc_args`).
- Use the client's style file with `doc-export docx in.md -o out.docx --reference client.docx`. Pandoc’s documented `--reference-doc` option uses styles and document properties (including margins, header and footer), not the template body. Reproduce required cover text or forms separately. With `--reference`, the wrapper's generated-reference styling flags do not override that file (`cmd_docx`); inspect the result rather than trusting the summary line.
- For reusable in-house Word settings, run `doc-export reference -o house.docx --font "Times New Roman" --size 12 --heading-color 0B3D91`. Without a supplied reference the wrapper generates one from the flags. A PDF does not inherit a DOCX template or its heading overrides; `cmd_pdf` sets paper, margins, main font, body size, line stretch and language.
- Prefer portable Markdown; for a forced break use a format-specific raw attribute (Pandoc User’s Guide, `extension: raw_attribute`): an `{=openxml}` fenced block with `<w:p><w:r><w:br w:type="page"/></w:r></w:p>` for Word and an `{=typst}` block with `#pagebreak()` for PDF. Check both results when authoring both.
- A mandated typeface is an exact requirement unless the recipient allows substitution. Check `typst fonts` first: `pdf_font` tries an installed mapped substitute if the requested font is absent and warns otherwise. Do not infer exact typeface, line breaks or page count from a fallback.

### Inspect the deliverable, not just the source

For a hypothetical limit of 20 pages, Times New Roman 12 pt, Letter and 1-inch margins:

```bash
doc-export docx proposal.md -o proposal.docx --font "Times New Roman" --size 12 --margins 1in --paper us-letter --max-pages 20
doc-export pdf proposal.md -o proposal.pdf --font "Times New Roman" --size 12 --margins 1in --paper us-letter
doc-export check proposal.pdf --max-pages 20 --text 30
```

- Use the explicit `check` for PDF. `cmd_pdf` prints the report but does not propagate its findings as a failure; `cmd_check` returns nonzero on reported problems. With Poppler installed, `report` reads page count and size, looks for unembedded fonts, absent fonts/text and private-use glyphs, and prints the requested first nonblank extracted lines. Inspect suspicious glyphs, actual font names (`pdffonts`), margins, cropped tables, page breaks and figures in the rendered document; extraction is a smoke test.
- For a hard DOCX limit, inspect the final DOCX in the recipient's required viewer. With `--max-pages` and LibreOffice available the wrapper attempts an estimated page count and warns on excess; a separate Typst PDF is not a measurement of the DOCX. Count only the sections defined by the submission rules. If the required viewer is unavailable, label its pagination unverified.
- If accessibility is required, check the final format separately. W3C Technique PDF3, “Ensuring correct tab and reading order in PDF documents”, tests a tagged PDF's actual reading/tab order. Poppler's extraction is not a screen-reader, keyboard or accessibility-conformance test.

## Examples

- The Word template already contains sample boilerplate → `--reference` will not copy its body. Put the required narrative in the Markdown; open the DOCX and check it against the template.
- The PDF has 21 pages against a 20-page limit → verify what counts, shorten the text if needed and re-export. Don't shrink a mandated font or infer that Word also has 21 pages.

## Checklist

- [ ] Recipient requirements and permissible defaults are recorded; filenames and formats match the request.
- [ ] Source and final files are saved; the requested settings, including actual fonts and paper, were inspected in each required format.
- [ ] PDF report and visual checks reviewed; final DOCX pagination checked in the required viewer or explicitly unverified.
- [ ] No assertion of accessibility, portal acceptance or identical pagination rests on converter success.
