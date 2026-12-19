---
name: mentor-first-customers
title: "First Customers: Pick a Channel and Test It"
description: "Finds how a product reaches its first customers and which channel earns the effort. Use after a launch that brought little, or to choose where to promote."
license: Apache-2.0
rules:
  - match((?i)\b(first|early|more)\s+(users|customers|clients|sales)\b)
  - match((?i)\bhow\s+(do|can|to)\b.{0,20}\b(get|find|reach)\b.{0,20}\b(users|customers|clients|traction|an\s+audience)\b)
  - match((?i)\b(distribution|traction|marketing\s+channels?|growth\s+channels?|go[- ]to[- ]market|launch(ed|ing)?)\b.{0,60}\b(not\s+working|nothing|no\s+results?|stuck|which|what|how|nobody)\b)
---

## Overview

Use when a product has some evidence of demand and too few people reach it. Produce a short list of channels to test, a cheap test for each, and the rule for choosing one.

## Mental model

The first customers come from direct, manual work by the founder, not from a channel that runs by itself. A channel is a repeatable way to reach buyers. Most channels will not work for a given product, so the job is to test a few cheaply and then put all effort into the one that shows results. This is how experienced founders and investors describe the work; no study has tested it against alternatives.

## Rules

1. Confirm demand evidence first with `mentor-demand-validation`. No channel fixes a product nobody wants.
2. For the first customers, recruit one by one. Name the specific people and the places where the narrow buyer already gathers, contact them directly and set each one up by hand. Builders avoid this out of shyness and because the numbers look small; founders and investors report it as the usual start.
3. List every plausible channel without filtering by taste, then pick the three most promising for this buyer.
4. For each of the three, design a cheap test that answers three questions: what does a customer cost through this channel, how many customers are available there, and are they the customers wanted now.
5. Keep tests small and fast. The aim is to learn whether a channel could work, not to grow. Fix the budget and the duration before starting.
6. When one channel shows results, drop the others and work that one until it stops growing.
7. Treat a launch as one event, not a channel. Judge it by what remains a month later, and plan several launches to different audiences.
8. Measure new customers and their source every week, and compare week with week.
9. Read the pattern:

| Observation | Break | Next step |
|---|---|---|
| Posted once in many places | No channel had a fair test | Pick three and give each a fixed budget and duration. |
| Only channels the person enjoys | Chosen by comfort | Add direct outreach and one channel they avoid. |
| Visitors arrive, nobody signs up | Message or audience mismatch | Run `mentor-cause-analysis` on the page. |
| Works by hand at small scale | Nothing is broken | Keep it manual until it repeats, then automate. |

## Examples

- "I launched on a product site, got a spike and then nothing." The launch was an event. Next step: find where the ten best users came from and what they have in common, then test direct outreach to fifty more like them.
- "I write blog posts and nobody reads them." One channel, chosen by comfort, with no test of the others. Next step: three tests of two weeks each, one of them direct outreach.

## Checklist

- [ ] Demand evidence present before channel work?
- [ ] Manual recruiting of named people tried or planned?
- [ ] Three channels, each with a test that answers cost, volume and fit?
- [ ] Budget, duration and the rule for choosing one set in advance?

## Composition / References

- Hand each test to `mentor-next-experiment`; use `mentor-paid-ads` when a test is paid advertising.
- [Graham: do things that don't scale](https://paulgraham.com/ds.html)
- [Weinberg: the Bullseye framework for getting traction](https://medium.com/@yegg/the-bullseye-framework-for-getting-traction-ef49d05bfd7e)
