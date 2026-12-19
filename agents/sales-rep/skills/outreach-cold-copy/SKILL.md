---
name: outreach-cold-copy
title: "Cold Email Copywriting and Follow-Up Templates"
description: "Cold email copy and follow-up templates: subject lines, openers, short bodies, soft asks, cadence. Use when drafting cold emails or LinkedIn messages."
license: Apache-2.0
compatibility: "Environment-independent; web search helps personalization research. Any OS."
rules:
  - match((?i)\b(template|subject line variants?|follow-?up templates?)\b)
  - content(follow-up) content(email)
  - content(subject line) content(outreach)
---

## Overview

Every first-touch message to a stranger is judged in seconds on three things: is it about me, is it short, and is the ask small. This skill holds the shared craft so every outreach type (sales, press, investor, partner, creator, link) uses the same rules and only the research and the ask change.

## Mental model

A cold message earns the right to a reply, not the sale. Each part has one job: the subject gets the open, line one proves you looked, the body states one relevant idea, the ask costs the reader almost nothing. Anything that does not do one of those jobs is cut.

## Rules

### Structure

| Part | Job | Limit |
|------|-----|-------|
| Subject | Get the open without deceiving | 2 to 6 words, lowercase is fine, no clickbait or fake "Re:" |
| Line one | Prove you looked | One specific, checkable fact about them or their company |
| Body | One idea, why it matters to them | 2 to 4 sentences |
| Proof | One number or name that is true | Optional, never invented |
| Ask | One low-friction question | "Worth a quick look?" beats "30 minutes Tuesday?" |

Whole first touch under about 100 to 150 words depending on audience. Plain text, one link at most, no attachments, no tracking pixel on first touch.

### Personalization depth

Real personalization is a reason, not a merge field. Rank by value:

1. A trigger event: funding, hiring, launch, a post they wrote last week.
2. A stated priority: from their site, talk, or filing.
3. A role-level problem you can name credibly.

Name-and-trivia ("loved your alma mater") reads as automation, especially to senior buyers. If you cannot find a real reason, the target is not ready for outreach.

### Cadence

- Sales prospecting: 4 to 7 email touches over 2 to 4 weeks, or up to 10 to 12 touches over 3 to 4 weeks when phone and LinkedIn are added (practitioner norms, not rules). Stop earlier for other audiences: editors, link targets and creators get two touches, investors three.
- Every follow-up adds one new angle or fact. "Just bumping this" is not a follow-up.
- Vary channel only where the channel allows it. Keep LinkedIn touches manual.
- Stop on a no, an unsubscribe, or a bounce. Record it so no later sequence re-contacts them.

### Words to avoid

Hollow phrases: "I hope this finds you well", "revolutionary", "synergy", "quick call to pick your brain". Hype words such as "free", "guarantee" and "act now" read as pushy, but a spam-word list is a weak deliverability signal; authentication, complaint rate and engagement decide inbox placement.

### Honesty

No fake threads ("Re:", "Fwd:"), no invented mutual contacts, no false urgency, no unverifiable claims. Results quoted from benchmarks are labelled as benchmarks.

## Examples

Bad: "Subject: Quick question!!! Hi {{first_name}}, I hope this finds you well. We are the leading provider of..."

Good: "Subject: your Q3 hiring post. Hi Priya, you posted three SDR roles last week, which usually means pipeline is the constraint. We help teams cut ramp time by pre-building the first 50 targets. Worth a quick look?"

## Checklist

- [ ] Subject honest, 2 to 6 words?
- [ ] Line one cites one specific, verifiable fact about them?
- [ ] One idea, one proof, one small ask?
- [ ] Under the length limit, plain text, one link at most?
- [ ] Each follow-up adds something new, with a stop rule?
- [ ] Nothing invented: no fake thread, contact, number, or urgency?

## Before sending

- Review deliverability before sending at volume; verify the applicable consent and opt-out requirements before any send.
- Base the research and the ask on the recipient and the purpose of the outreach.
