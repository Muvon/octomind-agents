---
name: mentor-funding-path
title: "How to Find Investors: Funding Path Check"
description: "Decides whether a project should take outside money, which kind, and how to find investors. Use for fundraising, bootstrapping, accelerators or grants."
license: Apache-2.0
rules:
  - match((?i)\b(investors?|fundrais\w+|raise\s+(money|funding|capital|a\s+round)|venture\s+capital|angel\s+(investors?|round)|seed\s+round|pre-?seed|pitch\s+deck|accelerators?)\b)
  - match((?i)\bbootstrap\w*\b.{0,60}\b(or|vs|versus|funding|money|raise|investors?)\b)
  - match((?i)\bhow\s+(do|can|to)\b.{0,20}\b(fund|finance)\b.{0,30}\b(project|startup|company|product|business)\b)
---

## Overview

Use when a person asks whether to raise money, where investors come from, or why investors do not answer. Produce the kind of money that fits, what must be shown to get it, and the first concrete steps.

## Mental model

Outside money is a tool with a price, not a sign of success. Few companies use venture capital: in US data on new businesses with employees, 0.5 percent received venture capital to start up (2017 data, published 2023), and in a 2025 Federal Reserve survey 2 percent of employer firms had received any equity investment in the previous 12 months. Look up the figure for the person's country before quoting one. Outside money does not remove risk either: of 431 venture-backed startups that shut down since 2023, 70 percent ran out of capital (2026). Venture investors earn their return from a few very large wins, so they need a company that can grow very large and fast. A good small business does not fit them, and that is not a failure. Investors pay for evidence, so the search for investors starts with what the founder can show.

## Rules

1. Ask what the money is for and what happens without it. "To do more of something that already works" is a strong answer. "To have time to find out what to build" is a weak one.
2. Match the kind of money to the situation:

| Situation | Fit |
|---|---|
| Profitable or close, steady growth, owner wants control | Stay self-funded. Loans repaid from revenue are an option later. |
| Software with paying customers, growth modest by venture standards | Funds built for small software companies, and individual investors called angels. |
| Very large market, fast growth, needs capital before revenue | Angels first, then a venture seed round. |
| Research-heavy work or a public good | Grants. |

3. Check readiness. Investors want to see a known customer and a product that is being adopted quickly. Y Combinator's guide, published in January 2016, calls growth of ten percent a week for several weeks impressive; look up what investors in this field ask for now. A founder without that should work on the product and talk to users before pitching.
4. Find investors in this order: people who already know the founder's work; founders an investor has backed, asked for an introduction after seeing progress; investors who have written about or funded this exact field. Research their posts and portfolio, then send a short email that is specific to them. Keep sending brief progress updates. Programmes with a demo day put many early investors in one room. A 2025 meta-analysis of 21 studies found a statistically significant positive average effect of accelerators on startups, with the size depending on programme length, cohort size, sponsor and region. The same analysis reports selection bias in who is admitted, so part of the effect may come from the choice of startups.
5. Run the search as one process over a few weeks with many investors in parallel, not one conversation at a time.
6. Explain every term in plain words before the person decides: equity is a share of the company; a convertible note or SAFE is money now that becomes shares later; dilution is the founder's share shrinking; control rights are what investors may decide. Legal documents need a lawyer.
7. State the cost. Fundraising takes weeks of the founder's time, and investors push for growth over profit. Say it when the person's own aims, such as control or a calm business, conflict with that.
8. Look up current, local facts with dates: active investors in this field and country, recent rounds, and each programme's present terms. They change often.

## Examples

- "I have a working product and no revenue. How do I find investors?" The honest order is evidence first. Next step: reach paying customers or fast usage growth, while building a list of twenty investors who funded this field.
- "Should I raise or stay self-funded?" Ask what growth the market allows and what the person wants to own in five years. A profitable niche product points to self-funding or a small-company fund.

## Checklist

- [ ] Purpose of the money and the plan without it stated?
- [ ] Kind of money matched to market size, growth and the founder's aims?
- [ ] Evidence an investor would ask for listed, with the gaps?
- [ ] Investor list built from research, with dated sources?
- [ ] Terms explained in plain words; lawyer named for documents?

## Composition / References

- Use `mentor-demand-validation` and `mentor-first-customers` to build the evidence investors ask for.
- [CB Insights: why startups fail, analysis of shutdowns (2026)](https://www.cbinsights.com/research/report/startup-failure-reasons-top/)
- [Seitz et al.: meta-analysis of 21 studies on the effectiveness of startup accelerators (2025)](https://link.springer.com/article/10.1007/s10961-025-10218-6)
- [Kauffman Foundation: sources of start-up capital for new businesses with employees, 0.5 percent venture capital (2023)](https://www.kauffman.org/wp-content/uploads/2023/06/Access-to-Capital-for-Entrepreneurs-Report-2-June-2023.pdf)
- [Federal Reserve Banks: Small Business Credit Survey, 2026 report on employer firms, funding received (2026)](https://www.fedsmallbusiness.org/-/media/project/clevelandfedtenant/fsbsite/reports/2026/2026-report-on-employer-firms/2026-report-on-employer-firms.pdf)
- [Y Combinator: a guide to seed fundraising (2016)](https://www.ycombinator.com/blog/how-to-raise-a-seed-round/)
- [Y Combinator: Aaron Harris on meeting investors (2019)](https://www.ycombinator.com/blog/aaron-harris-on-fundraising-and-meeting-with-investors)
- [TinySeed: terms of a fund for small software companies](https://tinyseed.com/program#program-faq)
