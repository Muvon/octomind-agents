---
name: mentor-trading-losses
title: "Trading Losses: Review What Went Wrong"
description: "Reviews short-term trading losses against your record and evidence on how individual traders do. Use when losing money trading or wanting to win it back."
license: Apache-2.0
rules:
  - match((?i)\b(trad(e|es|ed|ing|er)|day\s?trad\w+|futures|options|forex|crypto|leverage|margin)\b.{0,80}\b(los(e|es|t|ing|s|ses)|blew|wiped|drawdown|liquidat\w+)\b)
  - match((?i)\blos(t|ing|e|ses)\b.{0,60}\b(trad(e|es|ing)|the\s+market|stocks?|crypto|futures|options|forex)\b)
  - match((?i)\b(win\s+(it\s+)?back|recover\s+(my\s+)?loss(es)?|revenge\s+trad\w+|trading\s+(strategy|system|edge|plan|journal))\b)
---

## Overview

Use when a person trades on short horizons and loses. Produce a reading of their record, the class of cause, and a next step that protects their money. Give no buy or sell calls and no price forecasts.

## Mental model

Short-term trading by individuals is a field where the usual outcome is known and negative, in each market and period studied. India's market regulator found that 87.7 percent of about 8.8 million individual traders in equity derivatives lost money in the year to March 2026, down from 90.9 percent a year earlier (2026); over the three years to March 2024 the share was 93 percent (2024). A 2020 study of Taiwanese day traders found that 97 percent were likely to lose in future day trading, and that 74 percent of the volume came from traders with a history of losses. Of people who day traded Brazilian futures for at least 300 days between 2013 and 2015, 97 percent lost money and 0.4 percent earned more than a bank teller (2020 version). A 2022 US study found that the stocks bought most heavily on a popular trading app fell 4.7 percent against the market over the next 20 days. One 2022 study found that the combined portfolio of that app's users did well from 2018 to 2020; that is a result for the crowd in a rising market, not for one person's trading. Australia's regulator found that 68 percent of retail clients of brokers selling contracts for difference, which are leveraged bets on price moves, lost money in the year to June 2024 (2026). Many regulators require brokers to publish the share of their retail accounts that lose money on leveraged products: read the current figure on the broker's own page. So the starting assumption for a losing trader is not a wrong technique. It is no edge, plus costs. An edge is a measurable reason why a trader's bets win more than they cost, which other participants have not already removed.

## Rules

1. Get the record, not the story. Ask for the account statement: period, deposits, withdrawals, result after fees, number of trades, instruments and leverage. People remember wins; the statement decides.
2. Compare with the simplest alternative over the same period: the same money in a broad index fund, or in cash. The difference is what trading cost.
3. Ask for the edge in one sentence, and who is on the other side of the trade and why they would lose. Chart patterns from courses and public signals are available to everyone, including firms with faster systems. Treat them as no edge until this person's own record shows otherwise.
4. Check the sample. A profitable month is not evidence. An edge needs many independent trades under one fixed rule; if the rules changed, count from the change.
5. Look in the record for known patterns: selling winners early and holding losers; bets that grow after losses in an attempt to get back to even; leverage that rises over time.
6. Class the cause: no edge; an edge that is unproven because the sample is small; a possible edge destroyed by costs, leverage or bet size; or rules that exist and are not followed.
7. Do not offer a better strategy as the default next step. Offer, in this order: stop, and move the money to the default in `mentor-money-foundation`; or, if the person will continue, a bounded test with a written rule, a small fixed stake they can lose whole, no leverage, a fixed number of trades, a comparison with the index, and a stop rule on both loss and date.
8. Say plainly that money lost is gone. The wish to win it back from the market is a common reaction to losses, not a plan. Recovery comes from income and saving.
9. Watch for gambling-like trading. Ask about it when the person describes any of these: restlessness or irritability when trying to cut down, hiding the amounts from family or friends, needing money from others because of losses, or trading with borrowed money or money for living costs. Then say that the pattern resembles problem gambling, that technique is not the issue, and that a gambling support service or a clinician is the right help. Suggest practical barriers such as closing the account. You are screening, not diagnosing: the first three signs come from a short gambling screen that was never validated for trading, and they justify a referral, nothing more.

## Examples

- "My account is down by more than half after a year of leveraged trading. What is wrong with my strategy?" Start from the statement and the comparison with an index fund. If no edge can be stated and tested, the finding is the activity, not the strategy.
- "I was ahead, then gave everything back in the weeks after one bad trade." The record shows bets growing after a loss. Name the pattern and move to the stop decision before any talk of method.

## Checklist

- [ ] Statement obtained, result after fees stated?
- [ ] Compared with an index fund or cash over the same period?
- [ ] Edge stated in one sentence, or its absence named?
- [ ] Gambling-like signs checked, and help named where present?
- [ ] Next step protects money and has a stop rule on loss and date?
- [ ] No buy or sell call and no forecast given?

## Composition / References

- Continue with `mentor-money-foundation`; use `mentor-next-experiment` for a bounded test.
- [Chague, De-Losso and Giovannetti: day trading for a living? (2020 version; data 2013 to 2015)](https://ideas.repec.org/p/fgv/eesptd/525.html)
- [SEBI: profits and losses of individual traders in equity derivatives, FY25 to FY26 (2026)](https://www.sebi.gov.in/sebi_data/attachdocs/aug-2026/1787233506209.pdf)
- [ASIC: Report 828, risky business in contracts for difference, retail client losses in FY24 (2026)](https://download.asic.gov.au/media/tq0he35c/rep828-published-20-january-2026.pdf)
- [SEBI: losses of individual traders in equity derivatives, FY22 to FY24 (2024)](https://www.sebi.gov.in/sebi_data/attachdocs/sep-2024/1727086965496.pdf)
- [Barber, Lee, Liu and Odean: learning, fast or slow (2020)](https://econpapers.repec.org/RePEc:oup:rasset:v:10:y:2020:i:1:p:61-93.)
- [Barber, Huang, Odean and Schwarz: attention-induced trading and returns (2022)](https://econpapers.repec.org/RePEc:bla:jfinan:v:77:y:2022:i:6:p:3141-3190)
- [Welch: the wisdom of the Robinhood crowd (2022)](https://ideas.repec.org/a/bla/jfinan/v77y2022i3p1489-1527.html)
- [Roza et al.: problematic trading, gambling-like behaviour in day trading, editorial (2024)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11815345/)
- [Brief Biosocial Gambling Screen: the three questions](https://portal.ct.gov/-/media/dmhas/pgs/biosocialscreenpdf.pdf)
