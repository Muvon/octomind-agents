---
name: content-locale-humanize-de
title: "German Native-Fluency Calibration"
description: "Review localized German for meaning, register, spelling and locale conventions. Use with the native-fluency audit or when revising a translation."
license: Apache-2.0
compatibility: "Calibration data only; no tools required. Network access helps for usage checks."
rules:
  - match((?i)\b(translat\w*|locali[sz]\w*|native|fluen\w*|proofread\w*|transcreat\w*)\b) content(german)
  - match((?i)\bde-(DE|AT|CH)\b)
  - match((?i)\b(translat\w*|locali[sz]\w*|native|fluen\w*|proofread\w*|transcreat\w*)\b) match((?i)\bGerman\b)
  - match((?i)\b(translat\w*|locali[sz]\w*|native|fluen\w*|proofread\w*|transcreat\w*)\b) match((?i)\bDeutsch\b)
  - semantic(check if this German translation sounds native)
  - semantic(eliminate translationese from this German text)
---

## Overview

Set the intended market (e.g. Germany, Austria or Switzerland) and form of address from the brief. A quotation, legal name or interface label is not free prose to normalize.

## Rules

### Orthography and address

- The Rat für deutsche Rechtschreibung's Amtliches Regelwerk, §§65–66: capitalize formal Sie, Ihr and their inflections (Ihnen); ordinary du, ihr, dein and euer are lowercase, with capitalization also permitted for direct address in letters. Select du or Sie from approved copy, not an assumption about an industry.
- For a translated heading apply German capitalization to its components, including its first word, nouns and proper names (§§53, 55, 59), rather than capitalizing every major word. In Switzerland and Liechtenstein ss can be used in place of ß (§25 E2): Strasse is not a spelling error there. For Swiss federal texts, the Federal Chancellery’s Schreibweisungen, §2.1.1, uses «…»; check the publication before changing quotation marks elsewhere.
- Distinguish an ordinary genitive (Peters Brille) from a name whose spelling must be retained: §80 gives uses and exceptions for the apostrophe. Do not globally delete apostrophes from product or business names. For a split English-style compound, check the official word list: it gives Marketingexpertin (§37) and Marketing-Expertin (§45), not Marketing Expertin.
- The Rat's 2024 statement on the revised rules places internal gender markers such as * and : outside the core of official orthography; this is not a nationwide ban on a client's usage. Apply the publication's policy. If none is supplied, a neutral term such as Team is an option only when it names the same people.

### Editorial tests

- If two paragraphs start “Ein weiterer wichtiger Aspekt …”, try opening the second with the actual point. Keep a connector such as hingegen where it supplies a contrast. Neither the phrase nor a sentence-length band identifies authorship.
- Test a passive or von chain by naming the actor from the source, not an inferred one. In a translation of “eventually noticed”, verify the intended timing and perception before choosing schließlich or bemerkte; a word resembling the English one is not sufficient evidence of an error.

## Checklist

- [ ] Region, address and institutional policy are identified; names remain intact.
- [ ] Each proposed edit to a connector, passive or repeated adjective preserves the logical relation.
