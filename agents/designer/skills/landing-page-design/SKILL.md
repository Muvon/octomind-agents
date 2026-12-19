---
name: landing-page-design
title: "Landing Page Design: Art Direction and Motion"
description: "Design responsive landing pages and sales pages: choose a visual direction, storyboard useful motion, and test whether visitors understand the offer."
license: Apache-2.0
rules:
  - match((?i)\b(?:design|redesign|build|make|create|sketch|prototype|animate|mock up|style)\s+(?:(?:me|us|a|an|the|our|my|this|two|new|beautiful|bold|minimal|minimalist|cinematic|playful|responsive|animated|editorial|brutalist|product-led|mobile-first|saas|product|campaign|ecommerce|b2b|long-form|web)\s+){0,6}(?:landing[ -]pages?|sales[ -]pages?|marketing (?:sites?|pages?)|product launch (?:sites?|pages?))\b)
  - match((?i)\b(?:landing[ -]pages?|sales[ -]pages?|marketing sites?)\s+(?:(?:visual|interaction|art|motion)\s+)?(?:design|art direction|layouts?|wireframes?|storyboards?|animations?|motion|visual styles?|redesign)\b)
---

## Overview

Use this for a new page or a visual redesign. Deliver two meaningfully different directions, then develop one into a responsive layout and motion spec or the requested implementation. If a design system or an approved direction already exists, use it; don't invent a second concept to fill a quota.

## Mental model

Design from the visitor's decision, not from a gallery screenshot. Write one sentence: “A visitor arriving from ___ needs to decide ___; the strongest evidence we actually have is ___.” Keep that evidence and the primary action constant while comparing concepts. Change hierarchy, composition or how the proof is shown, not just the accent color.

## Rules

Choose a direction that makes the evidence legible. These are working patterns, not a ranking of what converts.

| Direction and when it earns its place | Build the first screen and the next section | Narrow screen or failure case |
|---|---|---|
| Editorial: the argument or founder’s expertise sells the service | Typeset a specific promise in display type; pair a captioned work sample with a short case narrative. Use a readable measure and a quiet text face. | Keep the claim, sample and caption together; drop marginalia before shrinking type. |
| Product-led utility: buyers need to know how the tool works | Put a real input and result beside the CTA. Follow with an annotated crop of the decisive step, not a wall of dashboard tiles. | Replace the full dashboard with a legible detail and caption; the demo is optional. |
| Art-directed commerce: material, scale or finish affects purchase | Lead with the product in use, then show scale, detail, price and purchase conditions. Use art direction rather than text baked into photography. | Choose the portrait crop explicitly; keep price and action off busy image regions. |
| Expressive launch: recognition and a single dated action matter | Use oversized type, hard edges or hand-drawn accents for one focal point. Follow with date, place or eligibility and the action in plain text. | Wrap the headline; remove overlaps and texture near controls. Keep the date legible without animation. |
| Trust-led sales: buyers must weigh cost or implementation risk | Set a restrained comparison grid: outcome, evidence with attribution, terms, next step. Show the basis and date of comparisons; don't manufacture testimonials. | Turn rows into labeled groups with the same reading order; keep units and qualifiers next to numbers. |
| Guided narrative: a change over time is the proof | Start with the final outcome; use a short sequence of labeled before/after frames below. Optional scroll progress can connect the frames. | Stack the frames in document order. No pinned scene, scroll hijacking or dragging required to reach the CTA. |

For each candidate sketch the first screen and one proof section with the actual headline, asset and action. Record the type roles, spacing rhythm, alignment, accent/contrast pair, imagery crop and the one visual device worth repeating. A row of interchangeable rounded cards isn't a direction. If proof is missing, name the required asset and use a labeled placeholder in the concept, not a fictional customer result.

### Motion and interaction

Storyboard a motion as trigger → changed state → purpose → static equivalent. Use short, interruptible feedback for disclosure, selection or confirmation; reserve expressive motion for one meaningful moment. If nothing would be harder to understand without it, start static. Keep the offer, evidence and CTA in the initial reading order, visible without JavaScript. Never require watching a sequence to learn a price or complete a task.

| Mechanic | Useful version | Fallback / check |
|---|---|---|
| Product demonstration | User starts a captioned loop or steps through labeled frames. Reserve the media dimensions and show a useful poster. | Offer a static sequence, pause and replay; no autoplay dependency. Check touch, keyboard and reduced motion. |
| Scroll-linked change | Add progress to chapters that are already readable. Feature-detect the exact CSS timeline syntax used. | Normal document scroll and all chapters visible if unsupported. Remove tracking and parallax for reduced motion. |
| State transition | Animate the relation between old and new states, e.g. selection moving to a different plan. The selected name and price update immediately. | Same focus, selected state and announcement without travel. Rapid repeated input must settle on the last selection. |

### Acceptance and handoff

1. Show the wide and narrow concept using the same real content. Ask a representative visitor without coaching: “What is offered? What convinced you? Show me what you'd do next.” Record their words and the first action, or label an expert walkthrough as such. A polished screenshot is not evidence of conversion.
2. Test the built page at a narrow 320 CSS px viewport, a wide viewport, text enlargement, keyboard-only, touch, motion reduction and disabled JavaScript. Inspect line breaks, image crops, contrast over the worst image area, reading/focus order, sticky overlays and the final CTA destination. For a form, exercise invalid, pending, error and success states without losing input.
3. Record the slow-device/network lab trace for the hero and first interaction; check field Core Web Vitals separately when traffic exists. Record viewport, input, result and any untested condition. Screenshots cannot verify focus or interaction latency.
4. For a sales experiment, choose one downstream outcome (e.g. completed qualified signup), a guardrail (e.g. error rate), and comparable traffic. Visual preference, gallery selection, keyword volume and lab speed do not establish conversion uplift.

## Example

Open the bundled `assets/two-directions.html` to compare two editable first screens for the same fictional offer. The first exposes the calculation; the second uses a ledger excerpt and a narrative. Both point to the same sample, work without JavaScript, and drop to one column without reordering the content.

For an invoice tool, compare an annotated before/after invoice against an editorial narrative with a real customer's example, not “blue” against “purple.” If arrival intent is “show me the export,” choose the before/after. On a phone show one cropped total with a text caption, above “See sample invoice.” A user-controlled replay may explain the calculation; the final total and link remain present without motion.

## Checklist

- [ ] The chosen direction names the decision, available proof, rejected alternative and reason.
- [ ] Handoff includes a narrow and wide layout, token roles, real copy/assets and interaction states.
- [ ] Every effect has a purpose and a usable static path. Evidence distinguishes observation, hypothesis and untested behavior.

## Composition / References

For implementation use the site's established stack. Keep keyword checks on changed public titles/descriptions and platform share previews separate from the page design verdict. See reference/evidence.md for expert sources, observed examples and the limits of each claim.
