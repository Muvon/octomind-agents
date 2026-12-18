---
name: content-white-papers
title: "White Paper and Case Study Template: Write, Design, PDF"
description: "Write a white paper or case study as a PDF: format, structure, evidence rules, page design and checks. Use for white papers and customer case studies."
license: Apache-2.0
compatibility: "Requires: pandoc, typst and poppler-utils (pdfinfo, pdffonts, pdftotext). Optional: qpdf for bookmark checks. macOS/Linux."
capabilities: shell documents
rules:
  - match((?i)\b(write|draft|create|produce|outline|structure|build)\s+(an?\s+|the\s+|our\s+|my\s+|this\s+)?(\d+[\s-]pages?\s+)?([\w/-]+\s+){0,2}white\s*papers?\b)
  - match((?i)\b(design|lay\s*out|format|typeset|style)\s+(an?\s+|the\s+|our\s+|my\s+|this\s+)?(\w+\s+){0,2}(white\s*papers?|(customer|client)\s+(case\s+stud(y|ies)|success\s+stor(y|ies))|case\s+stud(y|ies)\s+pdf)\b)
  - match((?i)\btemplates?\s+(for|of)\s+(an?\s+|our\s+)?(\w+\s+){0,2}(white\s*papers?|(customer|client)\s+(case\s+stud(y|ies)|success\s+stor(y|ies)))\b)
  - match((?i)\b(write|draft|create|produce|prepare|build)\s+(an?\s+|the\s+|our\s+|this\s+)?(\w+\s+){0,2}(customer|client)\s+(case\s+stud(y|ies)|success\s+stor(y|ies))\b)
  - match((?i)\b(turn|convert|make)\b.{0,50}\binto\s+(an?\s+)?(customer\s+|client\s+)?(case\s+study|success\s+story|white\s*paper)\b)
  - semantic(write a white paper that argues a position for business decision makers, 0.72)
  - semantic(turn this customer interview into a case study with measured results, 0.72)
  - semantic(design a branded white paper or case study as a pdf with cover and callouts, 0.72)
---

## Overview

A white paper argues a position or a solution for readers outside your organisation. A customer case study shows one customer's problem, what was done and what changed. Both are read as documents, often printed, so type, structure, evidence and page design decide whether they work. This skill picks the type and structure, builds the PDF from Markdown through a small Typst template, and holds release until the numbers and the customer's approval are in order.

## Mental model

- A white paper advocates a position or a solution to a problem for readers who do not know the writer, so it speaks to their problem first (Purdue OWL, Stelzner).
- Readers scan. In Nielsen Norman Group's study of web pages 79% of test users always scanned and 16% read word by word. Build the PDF so a scanner still gets the argument: descriptive headings, one idea per paragraph, the conclusion first.
- A number is a claim. A customer's result in marketing material is an endorsement under the FTC Endorsement Guides, so it needs a baseline, a period and an honest account of how typical it is.

## Rules

### Choose the type

Gordon Graham names three white paper kinds; a case study is a fourth document.

| Need | Type | Shape |
|---|---|---|
| Support a launch for technical readers late in buying | Backgrounder | Features, benefits and payback of one vendor's product |
| Draw readers with a countable promise | Numbered list | A numbered title; the points are the sections |
| Define and argue a major business problem for executives early in buying | Problem/solution | Factual discussion of the problem, then the kind of solution |
| Prove one customer's result | Customer case study | Problem, solution, outcome |

- Numbered list combines with either other kind. Backgrounder plus problem/solution does not work: the two draw different readers.
- Sources disagree on product-centred papers: Graham counts the backgrounder as a white paper, Stelzner would leave a product-centred paper to a data sheet. Follow Stelzner unless the brief asks for a backgrounder: lead with the reader's problem and name the product only after the business case is made.
- Annual or impact reports follow the same page design and evidence rules below: each figure keeps its baseline, period and source, and each beneficiary story passes the approval gate.

### Set the length

- White paper: 12 pages or fewer (Stelzner). If the topic needs more, split it into several papers. Read the page count from the built PDF.
- Case study: no source fixes a length. Keep it short; move full interviews and technical specifications to an appendix.

### Structure a white paper

1. Cover.
2. Contents, when the paper runs past a few pages.
3. Executive summary: the conclusion first (inverted pyramid, Nielsen Norman Group), then the evidence in one paragraph.
4. The problem, in the reader's terms. Stelzner's pair: "Solving the Time Management Dilemma with Technology" reads as education; "Groundbreaking TechWidget by XYZ Company Solves ..." reads as advertising.
5. Substance, chosen from Stelzner's list: history of the problem, a new class of solutions, what to look for in a solution, examples.
6. The solution, after the business case. Test: would you be convinced if someone handed you this paper?
7. Conclusion with one next step.
8. Sources.

### Structure a case study

Problem, solution, outcome, in this order (Media Shower's template): summary (customer, industry, headline result), background, challenge, solution, results, a direct customer quote, call to action, appendix. Pair each result with the reason it happened, shortcomings included. Direct quotes add credibility.

### Evidence and numbers

- Every statistic gets a source in its caption or footnote. Stelzner: quote reputable third-party sources for any claim with numbers. With no source, write the claim without the number.
- Every result states baseline, period, sample and how it was measured, for example "42 to 19 errors per 1,000 invoices, Q1 to Q3 2025".
- Compute percentages from the table you print, per team or segment, and make the headline true for the weakest one.
- If the featured result is not what customers generally get, state the generally expected result next to it, as clearly (16 CFR 255.2(b)).
- A customer quote must reflect the customer's honest view and not be reworded to distort it (16 CFR 255.1).
- Disclose any payment, discount, free product or other benefit the customer received (16 CFR 255.5).

### Design the page

| Item | Setting | Basis |
|---|---|---|
| Body size | 10 to 12 pt | Butterick, print |
| Line length | 45 to 90 characters including spaces; count a real body line | Butterick |
| Line spacing | 120% to 145% of the point size | Butterick |
| Side margins | 1.5 to 2.0 in at 12 pt; smaller type needs larger margins | Butterick |
| Bottom margin | About 0.25 in more than the top | Butterick |

- Cover: its own page with title, subtitle, organisation and date, with no running head or page number.
- Running head from page two: short title left, date right, a thin rule. Page number in the footer.
- Break content into small chunks: a few paragraphs per idea, then a subhead or a bullet list. Add sidebars and callouts (Stelzner). Charts are custom, never clip art.
- Figures: caption below, with the source. Tables: caption above.
- Every figure gets alternative text that says what it shows.

### Build the PDF

Template `wp.typst` for pandoc. It sets the metadata, the cover, the running head and the contents. Set the paper on every page call: a page call without `paper:` falls back to Typst's default, A4.

```typst
#set document(title: [$title$], author: ($for(author)$"$author$",$endfor$))
#set text(font: "Libertinus Serif", size: 11pt, lang: "en")
#set par(leading: 0.7em, spacing: 1.2em)
#set heading(numbering: "1.1")
#show figure.where(kind: table): set figure.caption(position: top)
#show quote.where(block: true): it => block(
  width: 100%, inset: (y: 0.6em), stroke: (top: 1pt, bottom: 1pt),
  text(size: 15pt, it.body))
#page(paper: "us-letter", margin: 1.5in, header: none, footer: none)[
  #v(2fr) #text(size: 28pt, weight: "bold")[$title$]
  #v(1fr) $for(author)$$author$$sep$, $endfor$ \ $date$
]
#set page(paper: "us-letter", margin: (x: 1.5in, top: 1in, bottom: 1.1in),
  header: context [
    #set text(size: 9pt)
    #document.title #h(1fr) $date$
    #line(length: 100%)
  ],
  footer: context align(right, text(size: 9pt, counter(page).display())))
#counter(page).update(1)
#outline(depth: 2)
#pagebreak()
$body$
```

```bash
pandoc wp.md -f markdown-smart --wrap=none -s --template=wp.typst -o wp.typ
typst compile --pdf-standard ua-1 wp.typ wp.pdf
```

- Front matter in `wp.md`: `title`, `subtitle`, `author` as a list, `date`, `lang`. Pandoc's smart typography writes `~` into the author after an abbreviation such as "Co.", and line wrapping can break a long author string; `-f markdown-smart --wrap=none` avoids both. Check Author in `pdfinfo`.
- A figure takes `![Caption](fig.svg){width=80% alt="what the chart shows"}`. Without `alt`, pandoc reuses the caption as alternative text; write a real description.
- Typst writes a tagged PDF by default. `--pdf-standard ua-1` adds accessibility checks and fails on an image without alternative text.
- Without a template, `-V papersize=us-letter -V mainfont="Libertinus Serif" -V fontsize=11pt --toc` gives size, font and contents; put margins in the YAML header as `margin: {x: 1.5in, y: 1in}`. The cover and running head need the template.
- The cover is unnumbered, so the printed page number is one lower than the PDF page index.

### Check the PDF

```bash
pdfinfo wp.pdf        # Pages, Title, Author, Tagged: yes, Page size
pdffonts wp.pdf       # emb column: yes on every row
qpdf --json --json-key=outlines wp.pdf   # one bookmark per heading
pdftotext -layout wp.pdf -               # text extracts in reading order
```

- A document title must be set: a viewer shows it in the window title (Typst `document` title; W3C technique PDF18).
- Measure line length on a body line of the extracted text. 11 pt Libertinus Serif on Letter with 1.5 in side margins sets about 85 characters a line, near the top of the range, so do not reduce the margins.
- These checks prove metadata, fonts and tags, not accessibility conformance. Open the PDF once in a screen reader or PDF checker for reading order.

### Release gates

- Case study: a named person at the customer approves the final text, quotes, numbers and logo use in writing. Approve again after any edit to a quote or number. Secure use of the customer's name and logo in writing as well, in the contract or by email (GitLab's public handbook requires this for every customer reference).
- Every statistic traces to a source line; no atypical result is shown as typical.

## Examples

Headline that fails its own table. Bad: "Cutting Invoice Errors in Half" over a table where team A fell 42 to 19 per 1,000 (down 54.8%) and team B 37 to 21 (down 43.2%). Good: "Cutting Invoice Errors by 43% to 55% in Six Months", with the table under it.

Unanchored result. Bad: "Acme saved 40% on costs." Good: "Acme's errors fell from 42 to 19 per 1,000 invoices between Q1 and Q3 2025 (baseline quarter: 12,400 invoices). Across customers on the same plan the generally expected fall is [median, period, sample]."

## Output format

Deliver the Markdown source, the template, the PDF, and release notes: page count, fonts embedded, approval on file or not needed.

## Checklist

- [ ] Type chosen; white paper at 12 pages or fewer, or split.
- [ ] Executive summary or case study summary leads with the conclusion.
- [ ] Every statistic has a source; every result has baseline, period and sample.
- [ ] Headline claims hold for the weakest segment.
- [ ] Customer approval in writing for the final text; any benefit to the customer disclosed.
- [ ] Line length 45 to 90 characters, line spacing 120% to 145%, margins per the table.
- [ ] Cover, running head and page numbers as specified; every figure has a caption and alternative text.
- [ ] pdfinfo shows title, author, Tagged yes; pdffonts shows all fonts embedded; bookmarks present.

## Composition / References

Blog-format case studies, plain Markdown to PDF or DOCX for submission rules, slide decks, chart design and SEO are separate jobs.

- Purdue OWL, "White Papers".
- Michael Stelzner, "A White Paper on White Papers".
- Gordon Graham's three white paper types, as summarised in Copy Engineer's "Hybrid White Paper Dos and Don'ts for Mixing the Three Archetypes".
- Nielsen Norman Group, "How Users Read on the Web".
- FTC Endorsement Guides, 16 CFR §§ 255.1, 255.2 and 255.5.
- Butterick's Practical Typography, "Line Length", "Point Size", "Line Spacing" and "Page Margins".
- Media Shower, "Best Practices for B2B Case Studies".
- GitLab handbook, Customer Advocacy, customer references.
- Typst reference, "Document", "PDF" and "Page".
- Pandoc User's Guide.
- W3C WCAG techniques PDF1 and PDF18.
