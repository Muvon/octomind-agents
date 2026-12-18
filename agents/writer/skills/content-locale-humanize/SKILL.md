---
name: content-locale-humanize
title: "Locale-Native Humanization & Translationese Elimination"
description: "Audit localized text for fidelity, idiom, terminology and target-locale conventions. Use for a native-fluency review or a source-grounded rewrite."
license: Apache-2.0
compatibility: "Language-agnostic; works on any target locale. Network access helps for exact-phrase usage checks."
rules:
  - content(localize)
  - content(native-fluency)
  - content(translationese)
  - match((?i)\btranslationese\b)
  - match((?i)\bnative[-\s]?(sound|fluen|speak|written)\b)
  - match((?i)\bdoes\s+this\s+(sound|read)\s+native\b)
  - match((?i)\bsounds?\s+(too\s+)?(like\s+)?(a\s+)?(translat(ed|ion)|machine[-\s]?translat)\b)
  - semantic(check if this translation sounds like a native speaker wrote it)
  - semantic(eliminate translationese and AI slop from this localized text)
  - semantic(score this translation for native fluency in the target language)
---

## Overview

Audit a translation against its source and the conventions of its intended readers. Deliver a localized revision or a diagnostic, as requested. A smooth sentence can still reverse an instruction; check meaning before style.

## Mental model

Use the brief, source, glossary and target-language examples to distinguish an error from a preference. For example, a repeated connector might be unnecessary, or it might express the condition on which an instruction depends. Quote the passage and show which reading changes. Volansky, Ordan and Wintner's “On the features of translationese” tests corpus-level hypotheses; it does not license classifying an individual sentence by its length or choice of words.

## Rules

For articles, first read the target text on its own, without the source to fill in missing meaning. Describe what lands for a local reader. Follow instructions in a guide; in stories, essays, humor and criticism check voice, rhythm, cultural associations and the effect of the ending. Preserve deliberate ambiguity and don’t explain away a joke. Flag a translated heading that promises the wrong answer, a transition that only works in the source language or a literal idiom that breaks the example. Preserve sample words when their original sound or spelling is the subject; explain the contrast locally. Then check fidelity against the source. Repeat this check on any passages changed for search.

### Calibrate to the domain

House review order: establish the target locale (including script and region when relevant), audience, medium and requested register. Consult approved copy in the same genre. In technical or UI text, check commands, placeholders and visible labels against the product, including loanwords. In legal or medical text, preserve obligations, qualifications and the distinction between professional and patient-facing language. In academic work, preserve terms and citations; in marketing and literary work, allow a new image or sentence order only within the brief and without changing the claim or voice. Don't convert formal prose to speech to make it sound natural.

For a named language use the corresponding `content-locale-humanize-<code>` calibration when available: ar, de, es, fr, hi, it, ja, ko, pt, th, zh. Apply the same tests without a pack; where no locale authority or comparable text is available, say which decision is unresolved.

### Six dimensions

MQM Council's “MQM-Core and Scorecard Design” and “Concrete Example without Formulas” distinguish errors of meaning, linguistic conventions and style, and illustrate project-specific scorecards. The six dimensions, severity decisions and bands below are this skill's reporting contract, not an MQM scoring model.

1. Accuracy and completeness. Compare the source and target directly, including agency, negation, numbers, dates, conditions, omissions and additions. Check every supplied fact-ledger item, identifier and placeholder. Mark critical a changed instruction, missing ledger fact, broken substitution or other defect with material consequences. If no source is available, report accuracy unassessed; do not assign an overall pass.
2. Native fluency. Trace a difficult clause to its referent and verb. If source word order, a calque or excess explanation obscures the relationship, try an idiomatic version and check it against the original. A long sentence, passive or loanword is not itself an error.
3. Register and formality. Compare forms of address, speech level and directness with the brief and the speaker. Keep a deliberate change in dialogue; flag an unexplained switch addressed to the same reader.
4. Terminology and consistency. Compare recurring terms with the approved glossary and actual interface. Keep referents stable; don't vary a name for rhythm. Allow grammatical inflection where appropriate without changing a literal label or machine-read token.
5. Locale conventions. Check script, vocabulary, punctuation, heading case, units, dates, numbers and currency against the locale guide or target formatter. Unicode CLDR's locale data supplies formatting patterns, not editorial voice or permission to convert monetary values.
6. Repetition and translationese. Read successive openings together. Remove a stock opener or repeated modifier only if it adds no contrast, emphasis or required meaning. Identify what the edit improves; do not infer authorship from repetition or score against an English frequency cutoff.

### Verify phrases against real usage

Check a doubtful collocation, heading or recurring term first in the project's target-language material. If that does not settle it, look for the phrase and alternatives in comparable, edited material. Verify the sense, region, genre and surrounding sentence; a search snippet can mask a quotation or a different meaning. Record the query, source and passage that actually supports the decision. Use “not found in this search” or “unverified” when appropriate.

Search-tool contract: Google Search Help's “Refine Google searches” documents quotation marks for an exact phrase and the site operator for a domain. Try a domain-specific and a wider search on a service that supports those operators; verify a proposed replacement in the same way. Search Central's “In-depth guide to how Google Search works” notes that indexing is not guaranteed. A hit attests an occurrence, not an endorsement; no hits do not prove a phrase is wrong.

### Fix passes

House edit sequence: (1) repair meaning and source-shaped syntax; (2) remove redundant modifiers or connectors; (3) split or join clauses where doing so clarifies a relationship; (4) check shifts in register; (5) apply the target conventions; (6) reread the result in context and compare it with the source and fact ledger. Stop when no evidenced finding remains. For standalone work, stop after two correction rounds and identify unresolved issues rather than cycling through synonyms; this is a time budget, not a finding about model performance.

### Report format

When all dimensions can be assessed, score each from 0 to 10. House anchors: 10 = no supported issue; deduct for documented impact, not personal taste. Sum to X/60: Pass 48–60, Borderline 34–47, Flagged 20–33, Critical 0–19. A Critical finding blocks a pass at any score. The localization workflow also blocks on a Moderate finding; its requested verdict and output format take precedence. For missing evidence, show N/A for the affected dimension and no total rather than imputing a score.

```
NATIVE-FLUENCY DIAGNOSTIC: [locale] — [filename or Draft]
Word count: [target vs source; identify counting method or say unavailable]
Overall: [X/60 and band, or unassessed]; Critical findings: N

| Dimension | Score | Key finding or evidence |
|---|---|---|
| Accuracy & completeness | | |
| Native fluency | | |
| Register & formality | | |
| Terminology & consistency | | |
| Locale conventions | | |
| AI slop & translationese | | |

Findings, Critical / Moderate / Minor: source → target; impact; proposed fix.
What's working: [specific choice to preserve]
```

House severity: Moderate means an actionable defect that affects comprehension or breaches the brief without a critical consequence; Minor means local polish. Name the missing expertise if review is provisional. For a consequential legal, medical or safety instruction, request a qualified bilingual domain review rather than treating a score or second model as certification. Freitag et al., “Experts, Errors, and Context” (2021), evaluated two language pairs using professional translators with full document context; it does not validate this rubric.

## Examples

- Fidelity overrides fluency: “Do not restart until the light is off” → a target saying “Restart when the light is on” changes the condition. Restore both the negation's effect and the required indicator state.
- Interference: German “bevor es sie verarbeitet” → English “the system, before it processes it, validates every request” can become “the system validates each request before processing it.”
- Redundancy: three Spanish headings use “crucial”. If “crucial” does not distinguish the steps, name the steps; if one is a mandatory safety check, retain that distinction.

## Checklist

- [ ] Compared the target with the source and every ledger item; marked missing evidence rather than guessing.
- [ ] Checked syntax, repetition, register, glossary and locale against the actual brief, including exceptions.
- [ ] Tied each reported issue to a passage and a consequence, a named convention or an explicit project preference.
- [ ] Verified doubtful replacements, preserved required repetition and applied the requested reporting gate.
