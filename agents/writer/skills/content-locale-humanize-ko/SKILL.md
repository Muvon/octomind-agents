---
name: content-locale-humanize-ko
title: "Korean Native-Fluency Calibration"
description: "Review localized Korean for meaning, register, spelling and locale conventions. Use with the native-fluency audit or when revising a translation."
license: Apache-2.0
compatibility: "Calibration data only; no tools required. Network access helps for usage checks."
rules:
  - match((?i)\b(translat\w*|locali[sz]\w*|native|fluen\w*|proofread\w*|transcreat\w*)\b) content(korean)
  - match((?i)\bko-KR\b)
  - match((?i)\b(translat\w*|locali[sz]\w*|native|fluen\w*|proofread\w*|transcreat\w*)\b) match((?i)\bKorean\b)
  - match((?i)한국어)
  - semantic(check if this Korean translation sounds native)
  - semantic(eliminate translationese from this Korean text)
---

## Overview

Anchor a Korean revision in the intended speaker, audience and product terminology. Evaluate the sentence in context rather than weighting its score by guesses about training data.

## Rules

### Spacing and terms

- The National Institute of Korean Language's 한글 맞춤법, articles 2 and 41, gives the principle of spaces between words but attaches a particle to the preceding word: 꽃이, 꽃에서부터. Correct 파일 을 to 파일을 in ordinary prose. Leave a deliberately displayed token or quoted erroneous input unchanged.
- Check a disputed loanword spelling in the Institute's dictionaries. For example, the Korean Basic Dictionary lists 메시지 in the sense of a message, and the Institute’s 온라인가나다 answer on 콘텐츠 / 컨텐츠 gives 콘텐츠 as the standard spelling. Transcribe a product label as displayed when directing a reader to it.

### Editorial tests

- Compare the actual surrounding notices before choosing 합니다체 or 해요체. Stay with the same relationship when addressing the same reader; preserve a shift to a quoted speaker. Do not assume every consumer interface uses one speech level.
- If every sentence starts with 그리고, 하지만 or 그래서, identify which joins express addition, contrast or result. Keep the necessary ones. Likewise test a phrase such as 파일을 통해 against what the file does in this particular instruction.
- For repeated 그/그녀, -들 or a passive formed with 에 의해, try a version with a clear actor and referent. Reject the edit if it changes who acted or whether the source specifies plurality. 중요한 is not a defect merely because it appears twice.

## Checklist

- [ ] Spacing and loanword corrections have a rule or dictionary entry; UI labels remain recognizable.
- [ ] Speech level, plurality, agency and logical links survive the rewrite.
