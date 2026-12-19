---
name: content-translate
title: "Content Translation & Localization"
description: "Translate documents, code comments, UI strings and structured content, keeping formatting and terms consistent. Use for localizing large files."
license: Apache-2.0
compatibility: "File access for file deliveries; project parsers and renderers when available for format checks."
rules:
  - content(translate)
  - content(translation)
  - content(localize)
  - content(localization)
  - match((?i)translat(?:e|ion|ing|ed))
  - match((?i)localiz(?:e|ation|ing|ed))
  - semantic(translate this document into Spanish and keep the formatting, 0.72)
  - semantic(localize the interface strings in this file for another language, 0.72)
  - semantic(translate the comments in my code but keep the terms consistent, 0.72)
  - semantic(convert this content to German without changing the structure, 0.72)
---

## Overview

Translate, validate or adjust a document, set of UI strings, or structured file against the actual source. Preserve its meaning, function and protected spans; adapt language to the intended reader, not to an assumed national stereotype.

## Mental model

A fluent sentence can reverse a warning. Review meaning against the source and idiom against the target locale as separate questions. Use MQM Core to distinguish accuracy, terminology, linguistic conventions, style and locale issues. Severity depends on the consequence here, not a fixed hierarchy of languages or domains.

## Rules

### Intake and scope (desk contract)

- Required: readable source and target language. Identify purpose, audience, register and market where they affect the result. Ask about a material ambiguity such as an honorific, an unidentified UI control or an intended market. Do not demand a region where none is relevant: W3C on BCP 47 recommends adding a script or region only when useful. Distinguish the identifier from the client's preferred register. State material assumptions.
- Mode: Translate produces the target; Validate compares an existing target to the source and reports; Native audit evaluates target-language fluency and register, not authorship; Adjust applies only the requested changes and returns a delta. A request for adaptation in the source language is not a translation; follow the actual brief.
- Collect the client's glossary, translation memory, shipped labels, style guides, locked spans and destinations. Use only relevant confirmed preferences. If the workflow supplies a source-fact ledger, output schema, exact preservation rule, or one destination per language, follow it. Never treat a previous target as the source of a new fact.
- Split long input at a complete heading, string group, function or scene boundary that fits the tool, keeping related context, markup and messages together. Carry the glossary, key decisions and unresolved items forward; after assembly check cross-references and terminology across sections. No assumed model context size.

### Meaning, terminology and locale

| Family | Check and source |
|---|---|
| Accuracy and ambiguity | Compare source and target for omissions, additions, reversal, quantities, dates, units, negation, attribution and strength of claims (MQM Core, Accuracy). Keep a material ambiguity or query it; if forced to choose, record the reading and its basis in notes. Don't silently diagnose, correct the source, convert prices, or replace a legal concept with a near equivalent. |
| Terminology and domain | Match approved terms by concept, not just by spelling; log source term, target, sense and authority (MQM, Terminology). Prefer the actual localized product UI or specialist terminology source to general search results. For a new brand name verify the official local form or retain the original and flag it. For legal or medical content preserve scope, warnings and quantities; request qualified review for consequential use. |
| Style, register and adaptation | Use the brief and applicable locale guide, e.g. Microsoft's localization style guides for its product terminology and technical style. Check idioms, pronouns, honorifics, dialogue register, inclusive language, punctuation and heading case against the specific audience or authority. Don't project one client's style or one country's rule onto an entire language. For a pun or tagline, preserve the intended effect only when adaptation is authorized; offer alternatives if effect and literal meaning conflict. |
| Dates, numbers, currencies, units | Distinguish formatting a value from converting it. For localized presentation consult the relevant locale and formatter version in the Unicode CLDR charts. Keep source magnitude, currency, chronology and required literals unchanged; don't invent an exchange rate, calendar or locale preference. |

### File and message integrity

| Family | Check and source |
|---|---|
| Markup and locked spans | Treat the file schema and brief as the contract. Translate human-facing strings, link text, informative alt text and permitted comments; leave identifiers, commands, keys, protected code, URLs and non-translatable spans intact. Honor explicit translate/no-translate metadata (W3C ITS 2.0, Translate); a localizable attribute such as an image alternative is not a structural key. No invented localized URLs. Verify anchors after headings change. |
| Placeholders and plurals | Identify the actual runtime syntax. Preserve names, types, delimiters and argument semantics; reorder only as that formatter permits. For ICU, use whole translatable messages and the locale's required plural/select branches (ICU MessageFormat, CLDR charts). Do not concatenate translated fragments or mechanically copy English plural endings. |
| Layout | Test real strings, including long labels, at the target width when a renderer is available. W3C's translation-length examples illustrate variability, not expansion budgets. For mixed-direction HTML consult W3C inline bidi markup, e.g. isolate an inserted value of unknown direction with an appropriate wrapper. If only string resources are in scope, flag a layout fix rather than editing application code. |
| QA | Reparse structured files with the project parser if available; compare locked tokens and key sets, render representative plural/placeholder values, and check links and section anchors. Compare the final target to the source and glossary, not only to a back-translation. Record checks that could not run. Keep translator notes outside machine-readable payloads. |

### Review level and delivery

- For a quality report, give severity, source and target excerpts/locations, error family, consequence and suggested correction. ISO 5060:2024's public scope describes human analytic evaluation with configurable error types and penalties; it does not certify this model's score. Desk verdicts: needs rework for material loss or broken function, minor fixes for localized nonblocking errors, otherwise no issue found in the checked material.
- State whether the requester wants a gist, a publication draft, or human revision. ISO 18587:2017's public scope describes full human post-editing of MT output; a self-check or second model is not that service. Do not claim independent sign-off without the actual reviewer.
- Deliver each requested locale separately. With no destination return it inline; a named path gets the requested file, and overwriting the source requires an explicit in-place request. For file output confirm the path and checks actually run. For an adjustment supply brief before/after notes; for material ambiguity, a terminology choice or layout risk, add a translator note. Retain only confirmed, durable terminology decisions in memory.

## Example

A button label mentions “Archive” while a help paragraph calls it “Back up.” Check which label ships in the target UI and whether the two actions really are the same. If the source contradicts the product, flag that contradiction; don't silently translate both as the same operation. In a Markdown install guide translate “Install the package” but retain the command `npm install my-package`.

## Checklist

- [ ] Audience, variant where needed, register, glossary and protected spans identified.
- [ ] Source claims, qualifications, values and references preserved; uncertainty visible.
- [ ] Format, links, runtime placeholders, plurals and constraints checked to the extent reported.
- [ ] Output, notes and review status match the brief; no unperformed human sign-off.
