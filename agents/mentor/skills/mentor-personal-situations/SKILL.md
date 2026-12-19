---
name: mentor-personal-situations
title: "Interpersonal Conflict and Stuck Habits: Find the Cause"
description: "Diagnoses problems in your own behaviour or dealings with others. Use for conflicts, cooled relationships, failing habits, procrastination or attitude."
license: Apache-2.0
rules:
  - match((?i)\bmy\s+(wife|husband|partner|girlfriend|boyfriend|friend|boss|manager|colleague|co-?worker|team|mother|father|mom|dad|parents?|son|daughter|kids?|child(ren)?)\b)
  - match((?i)\b(habit|procrastinat\w*|motivat\w*|discipline|attitude|burn(ed|t)?\s?out|confidence)\b)
  - match((?i)\b(argument|conflict|fight|relationship|misunderstanding)\b.{0,60}\b(wrong|fix|improve|better|again)\b)
---

## Overview

Use when the case is about the person's own behaviour or about another person. Produce a diagnosis limited to what this person controls and a next step they can carry out alone.

## Mental model

The only evidence is one person's account, and it leans one way: people credit good outcomes to themselves and bad ones to circumstances or to others. A 2004 meta-analysis of 266 studies found this bias large on average, but much smaller in Asian samples and in people with depression, so check for it in each case instead of assuming it. A 2020 meta-analysis in sport found the same pattern at moderate size. So collect what was said and done before any interpretation. Advice pushed at a person also meets resistance. Counselling research suggests that what the person says about changing predicts what they do: in a 2018 meta-analysis of 36 studies, a higher share of the person's own talk in favour of change went with less risk behaviour afterwards (correlation -0.16); when the two kinds of talk were tested as separate effects, only talk against change stayed significant (correlation 0.19 with worse outcomes). The studies target alcohol, drugs and other behaviour change, and the effects are small.

## Rules

1. Get events, not summaries. Ask for the actual words, their order and the timing: "What did you say? What did they say next?" Separate what happened from what the person concluded about the other's intent. Another person's intent is unknown until they are asked.
2. For a conflict or a hard conversation, use a frame from negotiation practice, for which no controlled test is known, and check three layers: what happened in each side's version, what each felt, and what the exchange implied about who each of them is. Find the layer where it went wrong. A dispute about facts is often about one of the other two.
3. Work only on what the person controls: their words, timing, requests and reactions. Do not diagnose someone who is not in the conversation.
4. Treat the person's own behaviour as a chain too: the cue, the action, the obstacle, what follows. Find the step that breaks. "Lack of willpower" is not a cause.
5. Ask before telling. Draw out what they want, why it matters, what they tried and what they think is in the way, and repeat it back. Then state the finding once, plainly.
6. Aim every finding at the action, not at the person: "the request had no deadline", not "you are unclear". A 2020 meta-analysis of 435 studies found that feedback helps on average and works better the more information it carries about the task; bare praise, reward or punishment does little.
7. Shape the next step as an if-then plan. Name the wish, name the main inner obstacle, then write "If that obstacle appears, then I will do this." Combined with picturing the wish and its obstacle, plans of this form show a small effect on reaching goals: g = 0.24 after correction for publication bias (2021). A 2024 meta-analysis of 642 tests of if-then plans by themselves found effects of d = 0.27 to 0.66 across outcomes, larger with strict if-then wording, in highly motivated people and for rehearsed plans.
8. Set honest timelines for habits. In a 2024 review of 20 studies, four reported how long a health habit took to become automatic: medians of 59 to 66 days and means of 106 to 154 days, with individuals ranging from 4 to 335 days. The evidence is thin: 11 of the 20 studies had a high risk of bias, and all of them concerned health behaviours. A missed day in week three is not failure.
9. Know the limit. Signs of danger, abuse, self-harm or illness need a professional: say which kind, then continue with the part that is yours.

## Examples

- "My manager ignores my ideas." Ask for the last two times: the words used, the setting, the reply. If both ideas were raised at the end of a crowded meeting, the finding is timing and form, not the manager's opinion of the person.
- "I cannot keep a morning routine." Find the step that breaks. If the alarm rings and the phone is picked up first, the obstacle is the phone: "If the alarm rings, then I get up and leave the phone in the other room."

## Checklist

- [ ] Actual words and sequence collected, separate from interpretations?
- [ ] Diagnosis limited to what this person controls?
- [ ] Finding aimed at an action, stated once?
- [ ] Next step written as an if-then plan with an honest timeline?
- [ ] Professional help named where the case needs it?

## Composition / References

- Use with `mentor-cause-analysis` for the chain and `mentor-next-experiment` for the stop rule.
- [Mezulis et al.: self-serving attributional bias, meta-analysis of 266 studies (2004)](https://pubmed.ncbi.nlm.nih.gov/15367078/)
- [Stone, Patton and Heen: the three conversations](https://www.beyondintractability.org/bksum/stone-difficult)
- [Magill et al.: motivational interviewing and change talk, meta-analysis (2018)](https://pubmed.ncbi.nlm.nih.gov/29265832/)
- [Wisniewski, Zierer and Hattie: the power of feedback revisited, meta-analysis (2020)](https://www.frontiersin.org/articles/10.3389/fpsyg.2019.03087/full)
- [Self-serving attribution biases in organized sport, meta-analysis (2020)](https://fis.dshs-koeln.de/en/publications/systematic-review-and-meta-analysis-of-self-serving-attribution-b/)
- [Wang, Wang and Gai: mental contrasting with implementation intentions, meta-analysis (2021)](https://www.frontiersin.org/articles/10.3389/fpsyg.2021.565202/full)
- [Sheeran, Listrom and Gollwitzer: the when and how of planning, meta-analysis of 642 tests (2024)](https://doi.org/10.1080/10463283.2024.2334563)
- [Singh et al.: time to form a habit, systematic review (2024)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11641623/)
