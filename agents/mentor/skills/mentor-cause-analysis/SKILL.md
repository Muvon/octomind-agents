---
name: mentor-cause-analysis
title: "Root Cause Analysis: Why an Effort Missed Its Result"
description: "Finds which step failed when an effort missed its result. Use when asked what you are doing wrong, why something is not working or what to improve."
license: Apache-2.0
rules:
  - match((?i)\bwhat\b.{0,25}\b(doing|did|going|went)\s+wrong\b)
  - match((?i)\bwhat('?s|\s+is|\s+was)\s+wrong\b)
  - match((?i)\bwhy\b.{0,60}\b(not\s+working|no\s+results?|nothing|fail(s|ed|ing)?|(doesn|didn|isn|won)'?t)\b)
  - match((?i)\b(no|zero)\s+(results?|sales|leads|replies|responses|conversions|sign-?ups|offers|interviews|customers|users)\b)
  - match((?i)\bnot\s+(get|getting|got)\b.{0,40}\b(results?|what\s+I\s+want|anywhere|traction)\b)
  - match((?i)\bwhat\s+(to|should\s+I|can\s+I)\s+improve\b)
---

## Overview

Use when the facts of a case are confirmed and the result is below what similar attempts get. Produce one main cause, the evidence for it, and the observation that would prove it wrong.

## Mental model

A result appears only when every step of a chain works, and the weakest step sets the output. This step is the constraint; improving any other step usually changes little. The first cause that comes to mind is often wrong. Doctors call stopping at it premature closure, and they counter it by asking what else it could be. These methods are aids for ordering thought. A 2020 review of 21 studies, mostly from hospitals, could not show that root cause analysis prevents the same failure from recurring: only two showed any gain in safety. A 2022 review of ten studies at the US Veterans Affairs health system found gains after the recommended changes, but the studies measured them in different ways. So hold the diagnosis as a hypothesis until the next experiment tests it.

## Rules

1. Rebuild the event before explaining it. Use the order of an after-action review: what was supposed to happen, what happened, why they differ, what to do differently. Do not accept a cause from the person as a fact about the event.
2. Describe the failure with an is / is not table. For each of what, where, when, how much and who, record where the problem shows and where it could show but does not. "People who click the ad leave the page; people who come from the newsletter sign up." The difference between the two columns points at the cause. Ask what changed near the time the problem began.
3. Draw the chain of steps for this field, taken from how practitioners describe it, not from guesswork. Put the person's numbers or observations on each step. The first step that performs far below normal is the constraint.
4. List at least three candidate causes. One of them must question the goal or the assumption behind the approach, such as the wrong audience, the wrong channel or the wrong aim, not only how well the work was done.
5. Test each candidate against the table. A true cause explains both what fails and what works. Drop the candidates that do not. A fact that conflicts with your favoured cause is a reason to keep looking, not noise.
6. Class the cause that survives: wrong expectation, wrong approach, right approach done badly, too little volume or time to tell, a measurement that hides the truth, or chance. If two causes survive, name the observation that would separate them; that observation is the next experiment.

## Examples

- "Ads get clicks but nobody buys." Is: paid visitors leave. Is not: visitors from search buy. The page works for people who were already looking, so the break is the match between the ad's promise and the audience, not the page.
- "I send applications and hear nothing." Split the chain: found, opened, read, invited. Zero replies across many applications points at the first screen, such as the summary or missing keywords, not at interview skill.

## Checklist

- [ ] Event rebuilt from facts the person confirmed?
- [ ] Is / is not table filled for at least what, when and how much?
- [ ] At least three candidates, one about the goal or approach itself?
- [ ] Main cause explains both what fails and what works?
- [ ] Observation that would prove the diagnosis wrong is named?

## Composition / References

- Run `mentor-expectation-check` first; hand the diagnosis to `mentor-next-experiment`.
- [Keiser and Arthur: meta-analysis of 61 studies of the after-action review, which improved training outcomes by 0.79 standard deviations (2021)](https://doi.org/10.1037/apl0000821)
- [AHRQ: the Kepner-Tregoe is / is not matrix](https://digital.ahrq.gov/health-it-tools-and-resources/evaluation-resources/workflow-assessment-health-it-toolkit/all-workflow-tools/kepner-tregoe-matrix)
- [Merck Manual: premature closure, anchoring and how to counter them](https://www.merckmanuals.com/professional/special-subjects/clinical-decision-making/cognitive-errors-in-clinical-decision-making)
- [Şimşit et al.: review of the theory of constraints, which aims to improve a system by focusing on its weakest link (2014)](https://doi.org/10.1016/j.sbspro.2014.09.104)
- [Auqui-Caceres and Furlan: systematic review of 128 studies on double-loop learning, the second type of learning in Argyris and Schön's model (2023)](https://doi.org/10.1111/emre.12615)
- [Martin-Delgado et al.: how much of root cause analysis translates into improved patient safety, a systematic review of 21 studies (2020)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7768139)
- [Shah et al.: does root cause analysis improve patient safety, a systematic review of ten Veterans Affairs studies (2022)](https://doi.org/10.1097/qmh.0000000000000344)
