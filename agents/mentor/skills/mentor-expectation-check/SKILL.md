---
name: mentor-expectation-check
title: "Realistic Expectations: Is Your Result Normal?"
description: "Tests whether an expected result was reachable, using similar past attempts. Use to ask if a result is normal, how long it takes or why it fell short."
license: Apache-2.0
rules:
  - match((?i)\b(is|was)\s+(this|that|it)\s+(normal|typical|realistic|expected)\b)
  - match((?i)\bhow\s+(long|much|many)\b.{0,40}\b(should|does|will|would)\s+it\s+take\b)
  - match((?i)\b(realistic|reasonable)\s+(goal|target|expectation|timeline|budget)\b)
  - match((?i)\bwhat\s+(should|can)\s+I\s+expect\b)
---

## Overview

Use before looking for a mistake. Many disappointing results are normal outcomes measured against a hope. Produce a verdict: the expectation was out of range, the result is within the normal spread, or the result is below it.

## Mental model

A person planning their own attempt reasons from its details and ends up optimistic. This is the inside view. The outcomes of similar attempts that already finished predict better. This is the outside view, and forecasting from it is called reference class forecasting. The method was built and tested on project costs and schedules: in a study of 107 major infrastructure projects in the UK and the US, the average cost overrun in the UK fell from 38 to 5 percent after the UK began requiring it in 2003 (2021 before-and-after comparison). It also beat a few familiar analogies in private-equity investment decisions (2012). For personal goals it is a reasoned habit, not a tested one. A 2023 review of 41 papers found that its effectiveness depends on how the reference class is defined, and no rule picks the right class, which is why rule 2 asks for two.

## Rules

1. Write the expectation as a number and a date. Ask where it came from: a seller's promise, one success story, a guess.
2. Pick the reference class: past attempts that match this one in what drives the result, such as field, starting position, budget and time. A class that is too broad is irrelevant; one that is too narrow has no data. When two classes are defensible, use both and report the range.
3. Find the spread of outcomes, not one average: the typical result, a good one, and the share that get nothing. Look for datasets, surveys, platform benchmarks and first-hand reports with numbers. Record who published each and when. Prefer figures from the last five years: markets, platforms and prices change, and an old benchmark can describe rules that no longer apply.
4. Place the person in the spread. Name what makes their case better or worse than typical, and adjust only as far as that evidence goes.
5. Check volume. Decide whether the attempt was large or long enough for the typical result to show. If a result normally comes once in fifty tries, twenty tries with nothing prove nothing. Say how much volume or time a fair test needs.
6. Give the verdict:

| Finding | What to say |
|---|---|
| The expectation is far above what the reference class gets | The expectation was the error. Reset the target with the person. |
| The result sits inside the normal spread | Nothing has failed yet. Name the volume or time needed before judging. |
| The result is below the spread at fair volume | Something in the execution is broken. Continue with `mentor-cause-analysis`. |
| No data exists for any defensible class | Say so. Give a rough range from first-hand accounts and label it weak. |

## Examples

- "I spent a small budget on ads and got no sales." Find typical click cost and the share of visitors who buy for this kind of product, then compute how many sales that budget could produce. If the answer is below one, the result is normal and the budget was too small to test anything.
- "I have been learning for three months and still cannot do it." Find how long learners with the same background and weekly hours usually take before deciding the person is slow.

## Checklist

- [ ] Expectation written as a number and a date, with its origin?
- [ ] Reference class named, with the reason it is comparable?
- [ ] Spread of outcomes sourced with URLs and dates, or the lack of data stated?
- [ ] Volume checked before any claim that something failed?

## Composition / References

- Continue with `mentor-cause-analysis` when the result is below the normal spread.
- [Flyvbjerg: reference class forecasting in planning practice (2007)](https://doi.org/10.1080/09654310701747936)
- [Park: before-and-after study of reference class forecasting on 107 infrastructure projects (2021)](https://doi.org/10.18757/ejtir.2021.21.2.5504)
- [Lovallo et al.: a reference class of analogies against a few familiar ones in private-equity decisions (2012)](https://doi.org/10.1002/smj.962)
- [Bärenbold: review of 41 papers on reference class forecasting (2023)](https://doi.org/10.1016/j.plas.2023.100103)
