---
name: mentor-skill-learning
title: "Deliberate Practice: Get Unstuck With the Next Drill"
description: "Finds why practice is not improving a skill and designs the next drill. Use when learning something new, feeling stuck or asking how to get better."
license: Apache-2.0
rules:
  - match((?i)\b(learn\w*|practi[cs]\w*|stud(y|ying|ied)|train\w*)\b.{0,60}\b(plateau\w*|stuck|not\s+improving|no\s+progress|too\s+slow|not\s+getting\s+better)\b)
  - match((?i)\b(plateau\w*|stuck|not\s+improving|not\s+getting\s+better)\b.{0,60}\b(learn\w*|practi[cs]\w*|skill|level)\b)
  - match((?i)\bhow\s+(do|can|should)\s+I\s+(get\s+better|improve)\s+at\b)
---

## Overview

Use when a person puts in time on a skill and does not improve, or wants to learn a field where they are a beginner. Produce the missing element of their practice and one drill that supplies it.

## Mental model

Time spent doing is not practice. Improvement comes from activities designed to raise the current level: a task that stretches one weak part, a clear target, and feedback soon enough to correct the next attempt. Researchers call this deliberate practice. How much it explains depends on the field: in a 2014 meta-analysis, as corrected in 2018, it accounted for 24 percent of the differences in performance in games, 23 in music, 20 in sports, 5 in education and 1 in professions. Use it to find what to fix, not to promise a result.

## Rules

1. Ask what a practice session contains: which tasks, for how long, and how the person knows whether an attempt was good.
2. Check four things. Does each session have a specific goal? Is the task at the edge of ability, so that some attempts fail? Is there feedback on each attempt, and how soon? Is there something that sees errors the person cannot see: a teacher, a recording, a reference solution, a test?
3. Split the skill into parts and find the weakest from evidence such as recordings, error logs or test results, not from how it feels.
4. Match the observation to the break:

| Observation | Break | Next drill |
|---|---|---|
| Repeats what is already comfortable | No stretch | Take the part that fails most and practise only that. |
| Cannot tell a good attempt from a bad one | No feedback | Add a check: a recording, a reference answer, a reviewer. |
| Feedback arrives after the next attempt is already made | Loop too slow to correct | Shrink the unit until feedback comes before the next attempt. It need not be instant. |
| Reads and watches a lot, produces little | Input without output | Produce first, then compare with a model answer. |
| Improves, but slower than hoped | Expectation | Run `mentor-expectation-check` for learners with the same background and hours. |

5. Judge whether the field rewards practice quickly. Regular rules and fast feedback do. Skilled judgement develops only in an environment regular enough to learn from, and feedback on long-term judgements is often delayed, sparse and ambiguous (2009 review of expertise research), so progress there is hard to see.
6. Give one drill with a measure and a review date. Hand it to `mentor-next-experiment` for the stop rule.

## Examples

- "I have studied a language for a year and still cannot hold a conversation." If the sessions are apps and videos, the break is input without output. Drill: ten minutes of speaking on one topic each day, recorded, then compared with a native answer to the same question.
- "My writing does not get better." If nobody reads it, the break is missing feedback. Drill: one short piece a week to one reader who marks where they stopped understanding.

## Checklist

- [ ] Content of a real session collected?
- [ ] Goal, stretch, feedback and error visibility each checked?
- [ ] Weakest part found from evidence?
- [ ] One drill with a measure and a review date?

## Composition / References

- Pairs with `mentor-expectation-check` and `mentor-next-experiment`.
- [Hambrick et al.: what deliberate practice is and how far the evidence supports it (2020)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7461852)
- [Macnamara et al.: deliberate practice and performance by field, meta-analysis (2014)](https://pubmed.ncbi.nlm.nih.gov/24986855/)
- [Macnamara et al.: corrigendum to the 2014 meta-analysis (2018)](https://pubmed.ncbi.nlm.nih.gov/29733772/)
- [Kahneman and Klein: when experience produces skill (2009)](https://pubmed.ncbi.nlm.nih.gov/19739881/)
