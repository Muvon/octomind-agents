---
name: content-ai-detect
title: "AI Text Detection: Evidence-Based Authorship Read"
description: "Reviews suspect text for documented AI assistance, source mismatches and unresolved provenance questions, without assigning authorship from style."
license: Apache-2.0
compatibility: "Read-only on the text under review. Web search and page fetch check suspect references. Saves a report only on request."
capabilities: webfetch
rules:
  - match((?i)\b(was|is)\s+(this|it|that)\s+(text\s+|essay\s+|article\s+|post\s+)?(written|generated|made)\s+by\s+(AI|ChatGPT|an?\s+(LLM|model|bot))\b)
  - match((?i)\b(detect|check|spot|tell|assess|scan)\b[^.!?\n]{0,40}\b(AI[- ]generated|AI[- ]written|written\s+by\s+AI|machine[- ]generated|machine[- ]written)\b)
  - match((?i)\bAI\s+(detector|detection)\b)
  - match((?i)\b(did|does|has)\s+(my\s+|the\s+)?(student|candidate|applicant|writer|author)\b[^.!?\n]{0,40}\b(use|used)\s+(AI|ChatGPT)\b)
  - match((?i)\b(AI|machine|LLM)[- ](authorship|written|authored|patterns?|typical)|\b(is|was|read|reads|detect\w*)\b[^.!?\n]{0,20}\b(AI|machine|LLM)[- ]generated\b|\bauthorship\s+(check|triage|read)\b|\bAs\s+an\s+AI\b|\bmachine\s+generation\b)
  - match((?i)\b(signs?|traces?|evidence)\s+of\s+(AI|ChatGPT)\b|\breads?\s+like\s+(ChatGPT|a\s+chatbot)\b|\bstyle\s+shift\b[^.!?\n]{0,60}\bmachine\b)
  - match((?i)\b(leftover|stray)\s+(prompt|chatbot)\b|\bchatbot\s+boilerplate\b|\bgeneration\s+artifacts?\b|\b(calibrated|banded)\s+(read|band)\b)
  - semantic(is this essay AI generated, 0.72)
  - semantic(does this text read like a chatbot wrote it, 0.72)
  - semantic(point out the AI sounding phrases in this draft with quotes, 0.72)
  - semantic(how likely is it that this article was machine written, 0.72)
---

## Overview

Inspect a text for verifiable provenance, unresolved source problems and questions worth asking. Return an evidence status, not a probability or a stylistic verdict. This is a read-only review, not a rewrite or a misconduct determination.

## Mental model

A reference can be wrong without being machine-generated. A pasted chatbot exchange can be an intentional quotation. A signed record can document a particular editing step without identifying who wrote every sentence. Keep factual accuracy, provenance and writing quality separate.

## Rules

### What counts as evidence

| Input | Check and interpretation |
|---|---|
| Drafts, revision records, a disclosed tool interaction | Match the artifact to the exact passage, date, version and action. State what that record establishes and what it leaves open; do not infer who operated a tool. For signed provenance, the C2PA FAQ describes assertions about an asset's history, not a guarantee that its content is true. Absence of a record is not proof either way. |
| Apparent prompt, placeholder or assistant reply | Quote the surrounding lines and ask whether the text is an example, template or incorporated exchange. Without corroborating context report only the text actually visible. |
| Suspect source or quotation | Open the cited work and compare the passage and attribution (AP on attribution and quotations). A broken link is unresolved; a source that says something else is a mismatch. Neither establishes authorship. |
| Style, length or author samples | Describe a difference only when the user asked about style and gave enough context. Note alternative explanations such as audience or editing. Do not count em dashes, vocabulary, sentence rhythm, clusters of “tells,” or differences from prior samples as authorship evidence. This desk has no validated stylistic classifier. |
| Detector score supplied by the user | Identify the tool, version if known, text and threshold. Report it as an external result, never as a probability this person used AI. Do not upload the text to a third-party detector as part of this review. |

### What detection studies support

- Weber-Wulff et al. found poor reliability for the tools and texts they tested and poorer results after obfuscation. Liang et al. observed false positives on non-native English writers' samples. Neither establishes a false-positive rate for the person, language or tool in front of you.
- Conversely, Jabarian and Imas, NBER working paper 34223, report strong benchmark performance for Pangram, including short passages in their tests. Do not say all detectors fail, impose a universal word-count cutoff, or convert a benchmark into a verdict on a mixed human/tool workflow.
- For a consequential decision, the desk rule is to request independent process evidence consistent with the applicable policy: e.g., a relevant revision or the author's explanation of a passage. Distinguish disclosed assistance from prohibited use. Do not recommend a penalty or identify a model or individual from style.

### Desk report contract

Read the whole supplied item. Record genre, purpose, versions, samples and the question being asked. Check external sources when accessible. For each observation give a short excerpt or locator, artifact/source checked, result, alternative explanation and unresolved question. Work one item at a time. No percentages, detector-evasion advice or rewrite.

Use exactly one descriptive status, not a likelihood band:

- “Documented process evidence”: a checked artifact supports a specific step; name that step and the limits.
- “Question to verify”: there is a specific lead but no corroborating record; name the check that would resolve it.
- “No process evidence supplied”: only the text, a score, or stylistic impressions are available. This does not authenticate human authorship.

Return the status, evidence, what it does not establish, and next step (or no action). If requested and writing is available, save the separate report to `ai-authorship-{slug}-{YYYY-MM-DD}.md`; slug = first six title/opening words, lowercase kebab case. Never alter the input.

## Example

“Certainly! Here is the revised abstract” appears inside a paper about chat interfaces. Quote the surrounding paragraph; if it labels a chatbot example, don't report the phrase as evidence about the author's prose. A nonexistent cited paper is a separate accuracy finding.

## Checklist

- [ ] Every observation has an artifact or excerpt; alternatives and limits are explicit.
- [ ] No stylistic attribution, probability, vendor identification from prose, or misconduct finding.
- [ ] Process evidence, source checks and editorial impressions are reported separately.
