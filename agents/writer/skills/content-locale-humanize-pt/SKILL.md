---
name: content-locale-humanize-pt
title: "Portuguese Native-Fluency Calibration"
description: "Review localized Portuguese for meaning, register, spelling and locale conventions. Use with the native-fluency audit or when revising a translation."
license: Apache-2.0
compatibility: "Calibration data only; no tools required. Network access helps for usage checks."
rules:
  - match((?i)\b(translat\w*|locali[sz]\w*|native|fluen\w*|proofread\w*|transcreat\w*)\b) content(portuguese)
  - match((?i)\bpt-(BR|PT)\b)
  - match((?i)\b(translat\w*|locali[sz]\w*|native|fluen\w*|proofread\w*|transcreat\w*)\b) match((?i)\bPortuguese\b)
  - match((?i)português)
  - semantic(check if this Portuguese translation sounds native)
  - semantic(eliminate translationese from this Portuguese text)
---

## Overview

Set the target market before selecting grammar, vocabulary or forms of address. Follow the requested variety without rewriting quotations or product labels into another country's usage.

## Rules

### Variant and spelling

- For an action in progress, estou fazendo and estou a fazer are viable constructions. Ciberdúvidas da Língua Portuguesa, “O gerúndio” and “Tendorreia”, documents the first in Brazil and parts of Portugal and the preference for the infinitive with a in standard European Portuguese. Don't mark a gerund wrong merely because the brief says Portugal.
- Use the actual interface, not script or spelling conversion, for product terms. Apple's parallel Portuguese instructions for finding files on iPhone and iPad call the app Arquivos in Brazil and Ficheiros in Portugal; the same articles use tela and ecrã. These are examples from that product, not proof of one term for all Portuguese speakers.
- For a disputed spelling consult the Academia Brasileira de Letras' Vocabulário Ortográfico for Brazil or the Vocabulário Ortográfico do Português for Portugal. Orthography does not settle whether você, tu or an address without a pronoun fits the speaker: take that choice from the brief and comparable material.

### Editorial tests

- If vou estar enviando translates a simple promise to send, try vou enviar. If the source actually promises an ongoing action, keep that aspect. Apply the same sense check to eventualmente: is the English saying “possibly” or “in the end”?
- If vale ressaltar and é importante destacar both introduce the same point, try stating it once. Keep além disso when it supplies a real addition, and keep jornada when it denotes the source's actual journey or product concept.

## Checklist

- [ ] Grammar, terminology and UI labels fit the requested variety; quotes and names retain their original form.
- [ ] The rewrite preserves duration, certainty and relationships rather than enforcing a word list.
