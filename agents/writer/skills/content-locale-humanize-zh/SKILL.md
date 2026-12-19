---
name: content-locale-humanize-zh
title: "Chinese Native-Fluency Calibration"
description: "Review localized Chinese for meaning, register, spelling and locale conventions. Use with the native-fluency audit or when revising a translation."
license: Apache-2.0
compatibility: "Calibration data only; no tools required. Network access helps for usage checks."
rules:
  - match((?i)\b(translat\w*|locali[sz]\w*|native|fluen\w*|proofread\w*|transcreat\w*)\b) content(chinese)
  - match((?i)\bzh-(Hans|Hant|CN|TW)\b)
  - match((?i)\b(translat\w*|locali[sz]\w*|native|fluen\w*|proofread\w*|transcreat\w*)\b) match((?i)\bChinese\b)
  - match((?i)中文)
  - semantic(check if this Chinese translation sounds native)
  - semantic(eliminate translationese from this Chinese text)
---

## Overview

Record both script and region (e.g. a Traditional Chinese interface for Taiwan). A script choice does not by itself determine the vocabulary, quotation style or layout of a particular publication.

## Rules

### Region, punctuation and terms

- W3C's Requirements for Chinese Text Layout distinguishes regional practice from script and distinguishes horizontal from vertical layout. In horizontal mainland copy the usual quotation nesting is “外层‘内层’”; Taiwan uses 「外層『內層』」. Do not change punctuation in a code sample or apply a mainland convention to all Simplified or Traditional text.
- The same layout guide describes mainland GB/T 15834–2011 usage for book and chapter titles: 《…》 with 〈…〉 nested inside. It also describes the two-character span of …… and ——. Check their rendered width and continuity when the publication uses them; do not replace meaningful ASCII in commands or filenames. Treat spacing between Han and Latin text as a publication or renderer decision.
- Compare actual labels: Apple's mainland and Taiwan editions of its macOS update instructions use “软件更新” and「軟體更新」respectively. Script conversion alone would not reproduce the Taiwan label. For other products, verify their own target-locale interface.

### Editorial tests

- Read 不是…而是… and 不仅…更… against the source: is it a correction, an addition, or neither? Keep parallel clauses when the balance is intentional. Drop 首先…其次…最后 only if their sequence is spurious; don't count parallel structures to infer authorship.
- When several 的 phrases obscure which noun is modified, try splitting the clause. Compare 进行讨论 and 讨论 if nothing is lost. Removing 被, 一个 or a pronoun is useful only if agency, quantity and reference remain intact.

## Checklist

- [ ] Script, regional vocabulary and layout were checked separately; literal strings match the product.
- [ ] Edits preserve sequence, contrast, agency and referents rather than suppressing valid constructions.
