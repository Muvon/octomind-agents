---
name: mentor-next-experiment
title: "What to Try Next: One Experiment With a Stop Rule"
description: "Designs one next step that tests a diagnosis, with a cap and a stop rule. Use when asking what to try next, or whether to continue, change course or quit."
license: Apache-2.0
rules:
  - match((?i)\bwhat\b.{0,20}\b(try|do|test)\s+next\b)
  - match((?i)\bwhat\s+next\b)
  - match((?i)\bnext\s+(step|move|to\s+try)\b)
  - match((?i)\bshould\s+I\s+(quit|stop|give\s+up|keep\s+going|continue|pivot|double\s+down)\b)
  - match((?i)\bwhen\s+(to|should\s+I)\s+(quit|stop|give\s+up)\b)
---

## Overview

Use once a diagnosis exists. Produce one action with a prediction, a cap, a stop rule and the meaning of each possible outcome.

## Mental model

The next step is a test of the diagnosis, not a larger copy of the last attempt. People continue too long because they decide whether to stop while already invested. Conditions for stopping that are written before the attempt, called kill criteria, move that decision to a moment when it can be made calmly. That people keep investing because of what they already spent is a measured effect: a meta-analysis of 98 effect sizes (2015) found it, with a size that depends on the kind of decision, and a pre-registered online experiment with 1,806 people (2025) found a moderate one, where a $2 higher ticket price added 1.3 minutes to a 14-minute task; the same paper found no significant effect overall in a field test and calls the effect elusive. That stop rules written in advance cure it is advice from practice with no controlled test, so treat the rule as a discipline, not a guarantee.

## Rules

1. Change one thing: the one aimed at the diagnosed constraint. At the small volumes of a personal test, several changes at once cannot be told apart.
2. Propose something the person has not tried. Repeating the same action is valid only when the diagnosis is too little volume or time.
3. Size it as the smallest version that still gives a readable answer. State the minimum volume or time below which the result means nothing.
4. Write the prediction before the start: the result expected if the diagnosis is right, and the result that would show it is wrong.
5. Run a premortem: suppose the experiment has already failed and list the most likely reasons. Remove the ones that are cheap to remove before starting. Evidence for this exercise is thin: a 2025 systematic review of bias in workplace safety, resting on 13 studies in all, names premortem analysis among the strategies with more potential than checklists. Use it as a cheap check.
6. Set the stop rule as a state and a date: "If by the 20th I do not have five replies, I stop this approach." Add a cap on money or hours. Add a review date to recheck whether the goal is still worth its cost.
7. Say what each outcome leads to. Prediction met: how to extend. Prediction missed: which candidate cause is next. Unclear: how much more volume settles it.
8. For "should I quit", separate the approach from the goal. Stop an approach when its stop rule is met. Drop a goal when the expectation check shows it is out of reach within the person's limits, or when its cost now exceeds what the result is worth to them. Money and time already spent are not a reason to continue.

## Examples

- Diagnosis: the ad reaches the wrong audience. Experiment: the same ad and page shown to one narrower audience, with a fixed budget, for one week. Stop rule: under a set number of sign-ups by day seven ends paid ads for this product for now.
- Diagnosis: requests to a colleague arrive with no deadline. Experiment: the next three requests each name a date and ask for a yes or no. Stop rule: if all three still stall after two weeks, the cause is elsewhere and the diagnosis is reopened.

## Checklist

- [ ] One change, aimed at the diagnosed constraint, not tried before?
- [ ] Prediction and disproving result written before the start?
- [ ] Cap, stop rule with state and date, and review date present?
- [ ] Each outcome mapped to what happens next?

## Composition / References

- Takes its diagnosis from `mentor-cause-analysis`.
- [Klein: performing a project premortem](https://comprobo24.github.io/assignments/performing_a_project_premortem.pdf)
- [Annie Duke: kill criteria and scheduled goal reviews (Wharton Nano Tool, 2023)](https://executiveeducation.wharton.upenn.edu/wp-content/uploads/2023/05/NanoTool-2023-05.pdf)
- [Roth et al.: meta-analysis of 98 effect sizes of the sunk-cost effect (2015)](https://link.springer.com/article/10.1007/s40685-014-0014-8)
- [Beknazar-Yuzbashev et al.: pre-registered experiments on the sunk-cost effect (2025)](https://doi.org/10.1016/j.jebo.2025.107352)
- [Bacci di Capaci and Sanderson: systematic review of debiasing strategies in occupational safety, including premortem analysis (2025)](https://doi.org/10.4236/ojsst.2025.153013)
