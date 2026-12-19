---
name: content-locale-humanize-it
title: "Italian Native-Fluency Calibration"
description: "Review localized Italian for meaning, register, spelling and locale conventions. Use with the native-fluency audit or when revising a translation."
license: Apache-2.0
compatibility: "Calibration data only; no tools required. Network access helps for usage checks."
rules:
  - match((?i)\b(translat\w*|locali[sz]\w*|native|fluen\w*|proofread\w*|transcreat\w*)\b) content(italian)
  - match((?i)\bit-(IT|CH)\b)
  - match((?i)\b(translat\w*|locali[sz]\w*|native|fluen\w*|proofread\w*|transcreat\w*)\b) match((?i)\bItalian\b)
  - match((?i)italiano)
  - semantic(check if this Italian translation sounds native)
  - semantic(eliminate translationese from this Italian text)
---

## Overview

Use the publisher's Italian locale and forms of address. Preserve literal names, domain terms and deliberate shifts between speakers.

## Rules

### Orthography and institutional usage

- Accademia della Crusca, “L'esatta grafia di qual è” and “Vademecum sull'accento”: write qual è without an apostrophe; distinguish acute perché and poiché from grave è. For the truncation of poco write un po’, not un pò (Crusca, “Ed ecco a voi… nientepopodimeno!”).
- In legal drafting, the Crusca's 9 March 2023 response to the Corte di Cassazione's equal-opportunities committee advises against asterisks and schwa in judicial acts. Apply it within that remit, not as a ban on private editorial usage. Elsewhere use the client's policy for titles and inclusive forms.

### Editorial tests

- Choose tu or Lei from the relationship and approved material, not an assumption about every app or institution. Keep a quotation in its speaker's register.
- Compare English “eventually” with a draft eventualmente: if it means “in the end” rather than “possibly”, render the outcome (e.g. alla fine). Check product language before replacing processare or supportare; an established technical sense is not an error.
- If “È interessante notare che…” precedes a finding, try stating the finding directly. Keep tuttavia when removing it would erase a contrast. Name the specific ambiguity or redundancy, not a supposed list of machine words.

## Checklist

- [ ] Orthographic corrections follow the named rule; the institution's policy has not been generalized.
- [ ] The revision preserves the speaker, technical sense, degree of certainty and contrast.
