---
name: content-locale-humanize-ja
title: "Japanese Native-Fluency Calibration"
description: "Review localized Japanese for meaning, register, spelling and locale conventions. Use with the native-fluency audit or when revising a translation."
license: Apache-2.0
compatibility: "Calibration data only; no tools required. Network access helps for usage checks."
rules:
  - match((?i)\b(translat\w*|locali[sz]\w*|native|fluen\w*|proofread\w*|transcreat\w*)\b) content(japanese)
  - match((?i)\bja-JP\b)
  - match((?i)\b(translat\w*|locali[sz]\w*|native|fluen\w*|proofread\w*|transcreat\w*)\b) match((?i)\bJapanese\b)
  - match((?i)日本語)
  - semantic(check if this Japanese translation sounds native)
  - semantic(eliminate translationese from this Japanese text)
---

## Overview

Identify who is speaking, to whom and in which medium. Use the requested register for each voice; a quoted statement need not use the same sentence ending as the surrounding instructions.

## Rules

### Style, honorifics and notation

- Compare the brief's approved notices or reference entries before choosing です・ます or だ・である. Treat the choice as editorial, not an immutable division between product copy and academic text. Check katakana terminology against the product's own labels rather than replacing all loanwords.
- The Council for Cultural Affairs' 敬語の指針 (chapter 2, “二重敬語”) explains that お読みになられる doubles the same honorific operation; お読みになる is sufficient. It also recognizes established exceptions. Determine the speaker and the person being respected before changing any honorific.
- For Japanese official documents, 公用文作成の考え方, I.5(1), uses 。 and 、 as the principle and permits ， in horizontal text. Do not switch punctuation because the source uses English commas. For client translation, use its named style guide (e.g. JTF日本語標準スタイルガイド); record its decisions on long vowels (コンピューター / コンピュータ), alphanumerics and spacing. JTF §2.3.1.1, for example, normally joins full-width and half-width characters without a space (JTF標準). Protect spaces that belong to a literal string.

### Editorial tests

- Where English “you” prompted あなた in every instruction, see whether the action is unambiguous without it. Retain the subject if two actors could otherwise be confused.
- Compare 保存することができます with 保存できます when the source promises the ability to save. Do not turn a capability into an imperative for brevity. Keep an ending such as ではないでしょうか if it expresses the speaker's actual uncertainty; remove it if the source states a requirement.

## Checklist

- [ ] Honorifics, sentence endings and subjects fit the speaker and actor.
- [ ] Punctuation and notation follow the relevant publication; modality and literal labels survive the edit.
