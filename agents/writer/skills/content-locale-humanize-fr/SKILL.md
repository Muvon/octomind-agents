---
name: content-locale-humanize-fr
title: "French Native-Fluency Calibration"
description: "Review localized French for meaning, register, spelling and locale conventions. Use with the native-fluency audit or when revising a translation."
license: Apache-2.0
compatibility: "Calibration data only; no tools required. Network access helps for usage checks."
rules:
  - match((?i)\b(translat\w*|locali[sz]\w*|native|fluen\w*|proofread\w*|transcreat\w*)\b) content(french)
  - match((?i)\bfr-(FR|CA|BE|CH)\b)
  - match((?i)\b(translat\w*|locali[sz]\w*|native|fluen\w*|proofread\w*|transcreat\w*)\b) match((?i)\bFrench\b)
  - match((?i)\bfrançais\b)
  - semantic(check if this French translation sounds native)
  - semantic(eliminate translationese from this French text)
---

## Overview

Establish the publication and locale (e.g. France or Québec) before changing spacing, vocabulary or forms of address. Distinguish a typographic convention from a change to the author's voice.

## Rules

### Typography and terminology

- In Québec copy following the OQLF's “Espacement avant et après les signes de ponctuation et les symboles”, put a no-break space before a colon. Before ; ! ? the table allows no space or a fine space; the Office itself uses no space. Do not apply this prescription automatically to French from France.
- In French government design-system quotations, guillemets enclose the text with no-break spaces (Système de design de l’État, “Citation”, règles éditoriales). For another publisher, use its typesetting rules. Do not insert typographic spaces in literal commands or identifiers.
- For the sense “to make sense”, the OQLF's “Faire du sens” recommends avoir du sens or être sensé. Choose the phrase that fits the sentence, rather than replacing every occurrence of faire or sens. Check fr-CA product terminology against its actual interface or the OQLF's Grand dictionnaire terminologique.

### Editorial tests

- Choose tu or vous from the brief or approved material for the same audience. Preserve a deliberate switch between characters. For inclusive wording, apply the client's policy: the French circular of 21 November 2017 concerns official drafting, particularly texts for the Journal officiel, not all French-language publishing.
- Compare “Cet article plonge dans…” with “Cet article décrit…” when the source promises a description; keep the metaphor if the writer develops it. Delete par ailleurs or cependant only if the transition still says what the source says. Repeated words in a passage do not establish its authorship.

## Checklist

- [ ] Typesetting follows the named locale and medium; the actual product terms and speaker's address are intact.
- [ ] Proposed edits distinguish a regional convention, a publisher preference and a shift in meaning.
