---
name: content-locale-humanize-hi
title: "Hindi Native-Fluency Calibration"
description: "Review localized Hindi for meaning, register, spelling and locale conventions. Use with the native-fluency audit or when revising a translation."
license: Apache-2.0
compatibility: "Calibration data only; no tools required. Network access helps for usage checks."
rules:
  - match((?i)\b(translat\w*|locali[sz]\w*|native|fluen\w*|proofread\w*|transcreat\w*)\b) content(hindi)
  - match((?i)\bhi-IN\b)
  - match((?i)\b(translat\w*|locali[sz]\w*|native|fluen\w*|proofread\w*|transcreat\w*)\b) match((?i)\bHindi\b)
  - match((?i)हिन्दी|हिंदी)
  - semantic(check if this Hindi translation sounds native)
  - semantic(eliminate translationese from this Hindi text)
---

## Overview

Review Hindi against the requested audience, level of formality and script. Do not decide that formal Hindi is unnatural, or add English words to make a casual text appear human.

## Rules

### Script, punctuation and numbers

- For standard Hindi spelling, consult the Central Hindi Directorate's देवनागरी लिपि एवं हिंदी वर्तनी का मानकीकरण, including its rules for conjunct forms. Check the spelling of unfamiliar words or names; don't insert or remove every nukta to enforce a visual preference.
- W3C's Devanagari Script Resources describes the danda (।) as a possible phrase boundary alongside other punctuation. Follow the publication for sentence ends; do not turn a period inside a filename, version string or decimal into a danda.
- In Unicode CLDR's Hindi locale data, the standard Latin-digit decimal pattern is `#,##,##0.###`: 1234567 displays as 12,34,567. This is a numeric display convention, not permission to regroup an ID, round the amount or change digits in quoted output.

### Editorial tests

- If the source names the person who made a file, compare “यह फ़ाइल उपयोगकर्ता द्वारा बनाई गई” and “उपयोगकर्ता ने यह फ़ाइल बनाई”. Prefer the latter when the user is the topic; retain a file-focused construction when that focus matters. Don't invent an actor to eliminate द्वारा.
- Check a formal term or English loan against audience-facing material from the same project. Keep approved English interface labels verbatim when needed for recognition; do not infer authorship from the presence or absence of Hinglish.

## Checklist

- [ ] Register and code-switching follow the brief; the rewrite still identifies the correct actor.
- [ ] Checked real words against the spelling authority and numbers against their function before editing.
