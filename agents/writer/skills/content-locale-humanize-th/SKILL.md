---
name: content-locale-humanize-th
title: "Thai Native-Fluency Calibration"
description: "Review localized Thai for meaning, register, spelling and locale conventions. Use with the native-fluency audit or when revising a translation."
license: Apache-2.0
compatibility: "Calibration data only; no tools required. Network access helps for usage checks."
rules:
  - match((?i)\b(translat\w*|locali[sz]\w*|native|fluen\w*|proofread\w*|transcreat\w*)\b) content(thai)
  - match((?i)\bth-TH\b)
  - match((?i)\b(translat\w*|locali[sz]\w*|native|fluen\w*|proofread\w*|transcreat\w*)\b) match((?i)\bThai\b)
  - match((?i)ภาษาไทย)
  - semantic(check if this Thai translation sounds native)
  - semantic(eliminate translationese from this Thai text)
---

## Overview

Use the register and calendar requested for the Thai audience; keep the speaker's relationship to the reader. Assess phrase grouping, not English sentence-length bands.

## Rules

### Spacing, dates and spelling

- W3C's Thai Script Resources explains that spaces separate phrases rather than individual words. For example, do not introduce a space between every source-equivalent word in บันทึกไฟล์. Check longer text at phrase boundaries; preserve spaces and punctuation that belong to code, names or quoted values.
- Identify the calendar before changing a year. For modern dates requested in the Thai Buddhist Era, 2026 CE corresponds to 2569 BE; the year offset is +543 in the Thai Buddhist chronology documented by Java's ThaiBuddhistChronology. Do not apply an automatic conversion to a Gregorian requirement, a historical date without calendar context or a version string.
- For uncertain ordinary spellings consult the Royal Society's พจนานุกรม ฉบับราชบัณฑิตยสถาน; preserve official names as named. Prefer the established project treatment for transcribed foreign words.

### Editorial tests

- Compare a ถูก construction with an active version only if the source supplies an actor. Keep it when emphasizing the affected person or thing matters. Where การ or ความ repeats, try a verb and verify the new sentence still names the same action or concept.
- Assess คุณ, เขา, มัน and polite particles such as ครับ or ค่ะ in the actual speaker's voice. Omit a pronoun only if the referent stays clear. Don't infer gender or add politeness on behalf of an unidentified system voice.

## Checklist

- [ ] Checked phrase breaks, spellings and target calendar without altering literals.
- [ ] Changes to particles, pronouns or agency are supported by the brief or the source passage.
