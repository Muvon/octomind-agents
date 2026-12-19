---
name: content-locale-humanize-ar
title: "Arabic Native-Fluency Calibration"
description: "Review localized Arabic for meaning, register, spelling and locale conventions. Use with the native-fluency audit or when revising a translation."
license: Apache-2.0
compatibility: "Calibration data only; no tools required. Network access helps for usage checks."
rules:
  - match((?i)\b(translat\w*|locali[sz]\w*|native|fluen\w*|proofread\w*|transcreat\w*)\b) content(arabic)
  - match((?i)\bar-(SA|EG|AE)\b)
  - match((?i)\b(translat\w*|locali[sz]\w*|native|fluen\w*|proofread\w*|transcreat\w*)\b) match((?i)\bArabic\b)
  - match((?i)العربية)
  - semantic(check if this Arabic translation sounds native)
  - semantic(eliminate translationese from this Arabic text)
---

## Overview

Use the named Arabic market and variety; if the brief asks for written Arabic without naming a dialect, Modern Standard Arabic is this pack's working default. Preserve dialect in quotations and dialogue.

## Rules

### Layout and numbers

- W3C's Arabic & Persian Layout Requirements documents both European digits (0–9) and Arabic-Indic digits (٠–٩) and shows the associated decimal and grouping marks, e.g. ١٬٢٣٤٫٥٦. Match the target formatter or publication, not a single rule for all Arabic. Check prose punctuation such as ، ؛ ؟ separately from punctuation inside code, identifiers and URLs.
- In mixed-direction output, preview the actual line with its punctuation: a Latin name, version number or URL can reorder visually next to Arabic. W3C's “Inline markup and bidirectional text in HTML” recommends tightly wrapping the whole opposite-direction phrase with its direction, e.g. `<span dir="ltr">C++</span>` in Arabic HTML. In a plain-text brief, report a display problem rather than inserting HTML.

### Editorial tests

- Compare يتم تحديث البيانات with تُحدَّث البيانات when the source says the data are updated. Choose on register and clarity; if the source identifies who updates them and that matters, preserve the actor. Likewise try a direct verb for قام بـ plus a noun only if tense, agent and meaning survive.
- Read حيث and لا شك أن in context: does the first express the intended relationship, and does the second add a level of certainty absent from the source? Cut في الختام only if the transition serves no purpose.

## Checklist

- [ ] Variety and level of formality match the speaker; an edit preserves agency and certainty.
- [ ] Numbers, punctuation and mixed-direction names survive in the requested medium.
