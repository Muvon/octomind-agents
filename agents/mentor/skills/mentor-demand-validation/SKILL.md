---
name: mentor-demand-validation
title: "Market Validation: Test Demand Before or After Building"
description: "Checks whether demand exists for a product or project and designs the cheapest test. Use when nobody uses what was built, or when choosing what to build."
license: Apache-2.0
rules:
  - match((?i)\b(nobody|no\s+one)\s+(uses?|wants?|buys?|needs?|cares?|signs?\s+up|pays?)\b)
  - match((?i)\b(validat\w+|product[- ]market\s+fit|customer\s+(interviews?|discovery)|is\s+there\s+(a\s+)?(demand|market))\b)
  - match((?i)\b(built|launched|shipped|released)\b.{0,60}\b(no\s+(users|customers|traction|sales|sign-?ups)|nobody|no\s+one)\b)
  - match((?i)\b(which|what)\s+(idea|project|product)\b.{0,30}\b(build|pick|choose|work\s+on)\b)
---

## Overview

Use when a product exists or is planned and nobody is asking for it. Produce a graded list of the demand evidence and one test that would add a stronger grade.

## Mental model

People who can build tend to build first and look for buyers afterwards. In an analysis of 431 venture-backed startups that shut down since 2023, 43 percent named poor fit between product and market as a cause and 70 percent ran out of capital; most shutdowns had more than one cause (2026). Opinions about an idea are cheap and kind. Only two things show demand: what people already did about the problem, and commitment, which means giving up something they value, such as money, time or reputation.

## Rules

1. Ask what evidence of demand existed before the building started: who asked for it, who paid, who solves the problem some other way today.
2. Grade each piece of evidence. Compliments and "I would use it" are weak evidence: stated intentions run well ahead of what people later do. Facts about what a person did in the past to solve the problem are useful. A payment, a pre-order, a signed trial or an introduction to the person who holds the budget is strong.
3. When the person plans to talk to potential customers, apply three rules from practice, which no study has tested: do not pitch the idea, ask about specifics in the past, listen more than you talk. Rewrite their questions accordingly. "Would you pay for this?" becomes "How do you handle this now? What did it cost you last time? What have you tried?"
4. Check the strength of the problem. People with a painful problem already spend money or time on a workaround. No workaround usually means no pain.
5. Narrow the buyer to one kind of person in one situation with one current alternative. "Developers" or "small businesses" is not a buyer.
6. Read the pattern:

| Observation | Reading | Next step |
|---|---|---|
| Praise, but nobody uses it | Polite interest | Ask each person for a commitment and count who gives one. |
| People sign up and do not return | Curiosity; the first use does not deliver | Watch five people use it and note where they stop. |
| People use it, nobody pays | Value is below the price, or the user is not the buyer | Find who holds the budget and make a real priced offer. |
| Few users, but they pay and stay | Demand is real; reach is the problem | Continue with `mentor-first-customers`. |

7. When choosing between ideas, favour the field the person has worked in and the buyers they can reach this week. In US data on high-growth startups, prior experience in the specific industry predicted much higher rates of success (2020).
8. State how many people of the same kind were asked. In interview research, new themes stop appearing after about 9 to 17 interviews with one kind of person (2022 review); a 2026 review of 58 studies on interviews in health research found no agreed number, and the lowest figures those studies recommend averaged 10 interviews. Three conversations show only a direction.

## Examples

- "I launched a tool, got a few hundred sign-ups and only two active users." Sign-ups came from curiosity. Next step: talk to the two active users about what they did before, then find ten more people in that exact situation.
- "Everyone I showed it to said it is a great idea." Nobody was asked to give anything up. Next step: ask five of them for a paid pre-order or a fixed hour of their time next week.

## Checklist

- [ ] Evidence graded as opinion, past behaviour or commitment?
- [ ] Buyer narrowed to one kind of person and situation?
- [ ] Current workaround and its cost established, or its absence noted?
- [ ] Next test asks for a commitment, not an opinion?

## Composition / References

- Use `mentor-cause-analysis` for the chain and `mentor-next-experiment` for the stop rule.
- [CB Insights: why startups fail, analysis of shutdowns (2026)](https://www.cbinsights.com/research/report/startup-failure-reasons-top/)
- [Fitzpatrick: the three rules of the Mom Test, summary](https://www.shortform.com/blog/what-is-the-mom-test/)
- [Azoulay et al.: age, industry experience and high-growth entrepreneurship (2020)](https://www.aeaweb.org/articles?id=10.1257/aeri.20180582)
- [Hennink and Kaiser: sample sizes for saturation in interviews (2022)](https://pubmed.ncbi.nlm.nih.gov/34785096/)
- [Hampton et al.: systematic review of how many interviews qualitative health studies need (2026)](https://doi.org/10.1308/rcsbull.2026.135)
- [Webb and Sheeran: how far changed intentions change behaviour (2006)](https://research.manchester.ac.uk/en/publications/does-changing-behavioral-intentions-engender-behavior-change-a-me/)
