---
name: content-locale-humanize-es
title: "Spanish Native-Fluency Calibration"
description: "Review localized Spanish for meaning, register, spelling and locale conventions. Use with the native-fluency audit or when revising a translation."
license: Apache-2.0
compatibility: "Calibration data only; no tools required. Network access helps for usage checks."
rules:
  - match((?i)\b(translat\w*|locali[sz]\w*|native|fluen\w*|proofread\w*|transcreat\w*)\b) content(spanish)
  - match((?i)\bes-(ES|MX|AR|419)\b)
  - match((?i)\b(translat\w*|locali[sz]\w*|native|fluen\w*|proofread\w*|transcreat\w*)\b) match((?i)\bSpanish\b)
  - match((?i)\bespañol\b)
  - semantic(check if this Spanish translation sounds native)
  - semantic(eliminate translationese from this Spanish text)
---

## Overview

Identify the audience before selecting address forms. A regional label such as es-419 does not specify one country's pronouns, vocabulary or institutional style.

## Rules

### Address, spelling and punctuation

- RAE/ASALE, Diccionario panhispánico de dudas (DPD), “voseo”, §2: vos is not confined to the Río de la Plata; it is also used in, for example, Guatemala, Nicaragua and Costa Rica. Match the audience's form of address and its verb agreement. Follow the brief for tú, vos, usted and plural address rather than changing dialogue to one global form.
- Ortografía básica, “Los signos de interrogación y exclamación”: enclose direct questions and exclamations in their opening and closing signs. Put the opening sign where the question starts: “Entonces, ¿qué hacemos?” In an ordinary running date, lowercase the weekday and month (Ortografía, §4.2.4.10.1).
- DPD, “tilde”: the adverb solo is unaccented where there is no ambiguity; the accent is optional where the writer judges the adverb/adjective distinction ambiguous. The same option applies to pronominal este, ese and aquel in an ambiguous context, not to every demonstrative. DPD, “comillas”, recommends «…» first in print, with “…” inside when quoting a quotation.
- DPD, “gerundio”: a following event is not automatically a faulty gerund. An immediate consequence or a clear logical succession can justify it. If the temporal order is unclear, use finite verbs that preserve it.

### Editorial tests

- Compare “Los datos son procesados” and “Los datos se procesan” in context. When who processes the data matters, preserve the named actor instead of applying a passive-to-se substitution.
- If several paragraphs begin “Es importante tener en cuenta…”, try starting with the information itself. Keep además or sin embargo when they carry addition or contrast. Verify the contextual sense of terms such as soportar in the actual product glossary; don't ban them as English lookalikes.
- House choice for inclusive wording: follow the client's policy. Use a collective such as el personal only if it covers exactly the group in the source; don't import another institution's policy as a language rule.

## Checklist

- [ ] Address and verb forms fit the specific audience; signs delimit the correct span.
- [ ] Optional or regional forms have not been marked wrong; changes retain actor, order and scope.
