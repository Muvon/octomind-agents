---
name: mentor-practitioner-research
title: "Case Studies and Post-Mortems: How Others Tried It"
description: "Collects and weighs first-hand accounts of people who tried the same thing, failures too. Use when a diagnosis or next step needs evidence from others."
license: Apache-2.0
rules:
  - match((?i)\bhow\s+(do|did|does|would)\s+(other|successful|experienced|top|the\s+best)\s+\w+)
  - match((?i)\b(what|who)\s+(actually\s+)?(works|worked|succeeded)\b)
  - match((?i)\b(case\s+stud(y|ies)|success\s+stor(y|ies)|post-?mortems?|best\s+practices?)\b)
---

## Overview

Use when the case needs evidence from people who tried the same thing. Produce three findings: what those who got the result did that this person did not, which failure most resembles this case, and which conditions the winners had that this person lacks.

## Mental model

Published experience is a filtered sample. Winners write and get written about; those who failed go quiet. In such a sample a practice that is only risky looks like a cause of success, because the people it ruined are missing. An expert's advice is also not equally reliable everywhere: judgment can be trusted where the field is regular enough to learn and the expert got feedback on their own decisions.

## Rules

1. Search for three kinds of account: people who got the result, people who tried the same and failed, and people who saw many attempts, such as surveys, datasets and reviewers.
2. Prefer first-hand accounts with numbers, dates and a stated starting position. Prefer accounts from the last five years, and from the last two for anything that depends on a platform, an algorithm, a price or a law. State the year of every figure. Use an older source only when nothing newer exists, and say so. Look in forums, postmortems, practitioner write-ups and interviews. Search with the words people use after the fact: "postmortem", "why it failed", "what I learned", "results after six months".
3. Grade every source on five points: first-hand or retold, has numbers or not, date, what the author sells, and how close the author's starting position is to this person's. Then leave the page and search what other sources say about the author and the outlet. This habit is called lateral reading. In a 2021 college classroom study it improved students' judgment of online sources; in a 2026 randomised study of 2,666 adults the gain was small and, two weeks later, no longer distinguishable from the control group.
4. For each practice the winners name, check whether the people who failed did it too. A practice both groups followed does not explain the success.
5. Judge the field. Where feedback is fast and clear, experienced advice carries weight. Where feedback is slow or noisy, treat confident advice as opinion and say so.
6. Keep the person's private details out of search queries. Search the situation, not the person.
7. Report every claim with its URL, and state how many accounts of each kind you read. If only success stories exist, say the evidence is one-sided.

## Examples

- Ten founders credit a bold launch stunt. Before recommending it, look for launches that used a stunt and went nowhere. If they are easy to find, the stunt is not the cause.
- An agency article says a channel "always works". The author sells that channel: record it as weak and look for a customer's own numbers.

## Checklist

- [ ] At least one failure account read, or the absence stated?
- [ ] Year stated for every figure, and older sources used only where nothing newer exists?
- [ ] Each source graded, and seller sources marked weak?
- [ ] Winners' practices checked against the failures?
- [ ] Every claim carries a URL; no private details went into queries?

## Composition / References

- Feeds the chain and the candidate causes in `mentor-cause-analysis`.
- [Denrell: undersampling of failure and false beliefs about what works](https://www.gsb.stanford.edu/faculty-research/publications/vicarious-learning-undersampling-failure-myths-management)
- [Kahneman and Klein: conditions for intuitive expertise](https://pubmed.ncbi.nlm.nih.gov/19739881/)
- [Brodsky et al.: lateral reading instruction in a college civics course (2021)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8012470)
- [Oswald et al.: randomised study of lateral reading and online search training with 2,666 adults (2026)](https://doi.org/10.1177/09567976261453813)
