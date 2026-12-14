---
name: ad-meta-operations
title: "Meta Ads Learning Phase, Testing and Scaling"
description: "Runs Meta ad accounts: campaigns per country and language, concept tests, learning phase, scaling, ad fatigue. Use when launching or scaling Meta ads."
license: Apache-2.0
compatibility: "Needs web search to re-check Meta help pages, whose thresholds change. No ad-platform API is connected; the plan is applied by hand in Ads Manager. Any OS."
rules:
  - match((?i)\b(meta|facebook|instagram|fb|ig)\b.{0,40}\b(learning\s+(phase|limited)|creative\s+(fatigue|limited)|ad\s+fatigue|ad\s+sets?|campaign\s+structure)\b)
  - match((?i)\b(learning\s+(phase|limited)|creative\s+fatigue|ad\s+set)\b.{0,60}\b(meta|facebook|instagram|ads?\s+manager)\b)
  - match((?i)\b(scale|scaling|kill|pause)\b.{0,40}\b(winning\s+ads?|losing\s+ads?|ad\s+sets?|campaigns?|budgets?)\b.{0,40}\b(meta|facebook|instagram)\b)
  - match((?i)\b(meta|facebook|instagram)\s+ads?\b.{0,60}\b(countries|per\s+country|several\s+countries|multiple\s+countries|languages?|translat\w+|locali[sz]\w+)\b)
  - match((?i)\b(countries|per\s+country|languages?|translat\w+|locali[sz]\w+)\b.{0,60}\b(meta|facebook|instagram)\s+ads?\b)
  - semantic(how should I structure my meta ads campaigns across several countries, 0.72)
  - semantic(my winning facebook ad got expensive, what do I do, 0.72)
  - semantic(when should I scale or kill a meta ad set, 0.72)
---

## Overview

This skill runs a Meta (Facebook and Instagram) ad account from week to week. It decides how campaigns split by country and language, how to test new creative without resetting the ads that already work, when to judge, scale or pause an ad, what to do when a winner gets tired, and how to carry a winner into other languages. The result is an account plan and a daily decision log that the user applies by hand in Ads Manager.

Ad copy slots, character limits and specs are in the `ad-meta` skill. Unit economics, conversion tracking setup and bid strategy are in `marketing-paid`. Sample sizes and general stop rules are in `marketing-experiments`.

## Mental model

Meta's delivery system learns per ad set. An ad set leaves the learning phase after about 50 results in the week after its last significant edit, and Meta lists which edits restart it: a new ad, any creative or targeting change, a new optimization event, a bid strategy change, a pause of 7 days or more, and budget or bid changes depending on their size. So the account is built to leave running winners alone, to put each new idea into its own ad set, and to change budgets rarely and on purpose.

Every rule below carries an evidence label:

- official: a Meta help page, quoted in References.
- measured: a study with a stated method.
- practitioner: an agency or vendor report, often from its own data.
- anecdote: one advertiser's own account, here mainly a 2025 run of 589 ads in 4 weeks for a personalized gift product sold in 16 languages.

Treat practitioner and anecdote numbers as starting defaults, tell the user which ones they are, and replace them with the account's own numbers after the first weeks.

## Rules

### Account structure by country and language

- Make one campaign per country when the countries differ in currency, price, offer, legal rules, language or who owns the budget. A campaign per country gives each market a fixed budget; one shared campaign budget moves spend toward the cheapest results, which may be the least valuable market (practitioner).
- Check the volume before splitting. Each ad set needs a weekly budget of about target cost per purchase x 50 to leave learning (50 is official, the formula is from `marketing-paid`). A country that cannot fund that shares an ad set with a neighbor of the same language and currency (Germany and Austria), or optimizes for an earlier event such as add to cart.
- Countries with several languages (Switzerland German, French and Italian; Belgium Dutch and French; Canada English and French) get one campaign or ad set per language, each with creative in that language. Meta predicts a person's language from signals such as device and browser settings, and says accuracy can't be guaranteed (official). Practitioners disagree on whether to set the language field or to target regions (French-speaking Romandy, Italian-speaking Ticino) and let the creative do the rest; when volume allows, test both.
- Inside a campaign, one ad set per concept (anecdote, and it follows from the official rule that a new ad restarts learning).
- Name every campaign with country code, language and goal, for example `CH-fr | Sales | Christmas`, so daily numbers can be read per market.

### Test concepts, not variations

- Put a new idea in a new ad set or a separate test campaign. Never add it to an ad set that holds a running winner: a new ad is a significant edit and sends the whole ad set back into learning (official).
- A concept is a different picture or scene, person, format or angle. The same picture with new text is a variation. Meta's creative diversity metric compares the images and video thumbnails in an ad set for similarity (official, marked as in development), and practitioners report near-identical visuals being delivered as one ad. Start a test with at least 3 distinct concepts (practitioner default).
- Keep few ads per ad set. "Running too many ads at the same time" is one of Meta's listed causes of Learning limited (official).

### Judge after 7 days, edit rarely

- No verdict before day 7. Meta recommends running its A/B tests for at least seven days and says edits during learning reset it (official); apply the same wait to manual concept tests.
- Size the test budget from the 50-a-week rule and the user's target cost per purchase. The anecdote account started each test at EUR 50 to 100 a day; use that only when the numbers fit.
- Change a budget at most once a day per ad set, and leave 3 to 4 days between scaling steps (practitioner; the anecdote account allowed one change every 12 hours). Meta says a large change may restart learning (USD 100 to 1,000 may, USD 100 to 101 is unlikely) and advises against frequent changes, but gives no percentage or frequency (official). A new budget applies in about 15 minutes, and after a mid-week change the rest of the week can spend up to 25% above the daily budget (official).
- Don't pause a winner for a week or longer: on unpause it re-enters learning (official).

### Count purchases in your own records

- Judge ads on orders in the shop or CRM, matched to the ad through UTM tags (content tag = ad ID), not on Ads Manager alone. Meta under-reports purchases since iOS tracking limits and cookie consent; reported gaps run from about 15% to 40% (practitioner). The anecdote account saw 35%.
- Once Conversions API is set up, one source treats a residual gap of 15 to 25% as normal and above 30% as a sign of broken tracking: Conversions API missing, or browser and server events without a shared event ID (practitioner). Fix tracking before judging any ad; the setup is in `marketing-paid`.
- Each day, log purchases per country from your own records next to Meta's count. Use the ratio to correct Meta's return on ad spend (ROAS) before a pause decision, and cross-check with total revenue divided by total ad spend.

### Scale or pause: daily table after day 7

Write break-even ROAS first: 1 divided by gross margin (40% margin gives 2.5).

| Situation, on your own numbers | Action | Evidence |
|---|---|---|
| Above break-even and spent its full daily budget yesterday | Raise the budget, +20% per step by default, only if the last raise was 3 or more days ago; the anecdote account used +40% | practitioner, anecdote; Meta: size of change matters |
| Above break-even, budget not fully spent | Leave it | anecdote |
| Below break-even for 3 days after the first 7 | Pause | anecdote |
| Spent 3 times the target cost per purchase with no purchase | Pause | `marketing-experiments` |
| Anything else | Touch nothing | |

### When a winner gets tired

- Ads Manager shows Creative limited when cost per result is above your past ads but under twice as much, and Creative fatigue at twice or more. Meta counts all recent views of the image or video, including from other campaigns of the Page. The status exists only for ad sets with one creative, and not for Advantage+ catalog ads, dynamic creative or Advantage+ app campaigns (official).
- How long a winner lasts varies. The anecdote account saw about a week at full budget before cost per purchase doubled; a 2026 vendor sample of 368 ads found a median active life of 18 days (practitioner).
- Don't add money to a tired winner. Build a new scene in the same layout (same hook, same text position, new setting, people or situation) and launch it in a new ad set (anecdote; the new ad set follows the official learning rules).

### Carry winners into other languages

- Localize proven winners only. People prefer to buy in their own language: in CSA Research's surveys of 8,709 and later 9,909 consumers, 76% prefer product information in their language and 40% say they would not buy from sites in other languages (measured survey of stated preference).
- Translate the headline and primary text and keep the picture when it has no text in it (anecdote: one account ran its winners in 16 languages this way). Text inside the image needs its own version per language: Meta's automatic overlay translation covers single image ads in Facebook and Instagram Feed, from English to a short list of languages such as Spanish, French and German (official). So design winners with the words in the headline, primary text or one swappable overlay line.
- Meta offers two options and recommends enabling only one of them (official):
  - Dynamic language optimization: one ad with a default language and up to 48 more, each with its own headline, primary text and, optionally, image.
  - Generative AI text translations: Meta translates primary text and headline itself, you can't edit the result, and only some language pairs are covered (English to 12 languages, German to English, Spanish to English).
- For markets that carry real budget, have a native speaker write the headline rather than using machine translation. Vendors report that natively written copy beats translated copy, but their numbers are unverified.
- Adapt what a translation misses: currency and number format (19,90 EUR with a decimal comma in Germany and France), date format, local gift dates and holidays (Nikolaus on 6 December in Germany, Austria and Switzerland), formal or informal address (du or Sie, tu or vous) kept the same across the brand, and delivery cut-off dates per country before a holiday.
- Check local rules per country: Meta stopped political, electoral and social-issue ads in the EU from October 2025 (official), and some categories such as alcohol, health and finance carry national limits.

### Creative ideas worth a test

These come from the single anecdote account and found no independent confirmation. Test each as its own concept; never present them as rules.

- Show the product in use rather than explaining it with arrows and labels. In that account, the same couple in the same ad set fell from ROAS 4.53 to 0.96 when arrows were added.
- An illustrated or cartoon scene against photorealistic AI people (ROAS 4.62 against 1.23 there). Related evidence: Meta marks images made or heavily edited with AI with an "AI info" label (official), and a field experiment on Meta found an AI avatar got 38% fewer clicks than a human presenter (measured, one campaign in Colombia).
- The message inside a phone screen people read every day: a lock-screen notification, a notes list, a search or input field.

### Guards

- Don't claim to have changed an ad account; hand over the settings to apply.
- Don't present a practitioner or anecdote number as a Meta rule; label each one.
- Don't advise editing an ad set in learning unless it is losing money.
- Re-check thresholds on Meta's help pages with web search before quoting them as current.

## Examples

- "We sell in 9 European countries, how should I set up Meta?" Ask for margin and target cost per purchase, run the volume check per country, make one campaign per country, split Switzerland by language, and group small markets that share language and currency.
- "Should I add my new ad to the ad set that's winning?" No: put it in a new ad set, because a new ad restarts learning for the winner too.
- "My best ad's cost per purchase doubled." Check the Creative fatigue status and your own purchase count, keep the budget, and launch a new scene in the same layout in a new ad set.
- When the user cannot be asked, take margin and target cost per purchase from the brief, label them as assumptions, and use the default thresholds above.

## Output format

Save `meta-ops-[product].md`:

```markdown
# Meta Account Plan: [Product]
## Economics
[gross margin, break-even ROAS, target cost per purchase, daily and monthly caps, each labeled user / benchmark / assumption]
## Structure
| Campaign (country-language-goal) | Ad sets (one per concept) | Daily budget | Language setting | Events per week needed |
## Test Plan
[concepts, start date, verdict date = start + 7 days, budget per ad set]
## Daily Decision Log
| Date | Ad set | Own purchases | Meta purchases | Ratio | Corrected ROAS | Budget spent? | Action (scale / leave / pause / none) |
## Localization Sheet
| Winner | Market | Headline (native) | Primary text | Image text? | Local details (currency, holiday, address form) |
```

## Checklist

- [ ] Break-even ROAS and target cost per purchase are written and used in every decision.
- [ ] Every ad set can fund about 50 purchases a week, or optimizes for an earlier event.
- [ ] No new ad goes into an ad set with a running winner.
- [ ] Each test has 3 or more distinct concepts and a verdict date 7 days out.
- [ ] Decisions use your own purchase count, corrected against Meta's.
- [ ] Budget changes: at most one per ad set per day, step size stated.
- [ ] Every localized winner has native headline text and no untranslated text inside the image.
- [ ] Every number is labeled official, measured, practitioner or anecdote.

## References

- [About significant edits and the learning phase](https://www.facebook.com/business/help/316478108955072), official, read 2026-12-14: edit list, budget-size examples, pause of seven days.
- [About the learning phase](https://www.facebook.com/business/help/112167992830700) and [About learning limited](https://www.facebook.com/business/help/269269737396981), official, read 2026-12-14: about 50 results a week; too many ads as a cause.
- [Creative fatigue recommendations](https://www.facebook.com/business/help/1346816142327858), official, read 2026-12-14: Creative limited under 2x, Creative fatigue at 2x.
- [Creative diversity](https://www.facebook.com/business/help/2371176336684086), official, in development, read 2026-12-14.
- [Best practices for A/B tests](https://www.facebook.com/business/help/290009911394576), official, read 2026-12-14: at least seven days.
- [Change your budget](https://www.facebook.com/business/help/196976447912140) and [About changing your daily budget](https://www.facebook.com/business/help/525189242169568), official, read 2026-12-14: 15 minutes to apply, up to 25% weekly flexibility.
- [Audience language settings](https://www.facebook.com/business/help/1024084489118213), official, read 2026-12-14.
- [Dynamic language optimization](https://www.facebook.com/business/help/594069204359830) and [Generative AI translations](https://www.facebook.com/business/help/1498029841494157), official, read 2026-12-14: 48 extra languages, translation pairs, overlay limits.
- [Ending political and social-issue ads in the EU](https://about.fb.com/news/2025/07/ending-political-electoral-and-social-issue-advertising-in-the-eu/), official, 2025-07.
- [AI info labels](https://www.meta.com/help/artificial-intelligence/355108217670024/), official, undated.
- [CSA Research: Can't Read, Won't Buy](https://csa-research.com/l/cant-read-wont-buy), measured survey, 2020 and later edition.
- [AI avatar field experiment on Meta](https://www.mdpi.com/0718-1876/21/10/337), measured, 2026-09.
- [AdRiseLab: creative fatigue data](https://adriselab.com/blog/meta-creative-fatigue-vs-failure-data), practitioner, 2026.
- [Ad Adastra: Meta vs GA4 gap](https://adadastra.com/en/2026/06/30/meta-ads-vs-ga4-discrepancy/), practitioner, 2026-06.
- [Page One Formula: Meta ads in multiple countries](https://pageoneformula.com/running-meta-ads-in-multiple-countries-campaign-structure-for-ecommerce/), practitioner, 2025-26.
