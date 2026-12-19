---
name: seo-content-audit
title: "On-Page Content SEO Audit"
description: "On-page SEO content audit: titles, meta descriptions, headings, search intent, answer placement, E-E-A-T. Use when auditing the content of URLs."
license: Apache-2.0
compatibility: "Needs page fetching and search for the target and comparison sample. Feature observations require actual captures."
rules:
  - content(on-page)
  - content(meta description)
  - content(EEAT)
  - content(E-E-A-T)
  - match(\b(audit|review|inspect)\s+[^.!?\n]{0,40}(content|page|article|post)\b)
  - match(\b(on-?page|onpage)\s+seo\b)
  - match(\b(title\s+tag|meta\s+(description|tag)|heading\s+structure)\b)
  - match(\b(search\s+intent|intent\s+match|user\s+intent)\b)
  - match(\b(answer-?first|featured\s+snippet|extractable\s+passage|ai\s+citation)\b)
  - match(\b(e-?e-?a-?t|experience\s+signal|author\s+byline)\b)
  - match(\binformation\s+gain\b)
  - semantic(audit the on-page SEO of this article)
  - semantic(check if this page is structured for AI citation)
  - semantic(diagnose content gaps against the ranking competitors)
  - semantic(review search intent match for this page)
  - semantic(check E-E-A-T signals on this content)
---

## Overview

Audit a served page against a real reader task and a documented sample of search results. Return excerpts, gaps and fixes, not an estimate of ranking lift. For a GEO request, audit only the content relevant to the specified question.

## Mental model

A competitor is a comparison, not a template or proof of what Google rewards. Google Search Central’s “Creating helpful, reliable, people-first content” asks about audience, originality, trust and whether readers can achieve their goal. Use those questions for self-assessment, not as a numerical scoring system.

## Rules

House evidence protocol: record the URL, target query, search provider, locale, date, sampled URLs and inaccessible results. Read the target and relevant comparators; include community questions only with relevant, inspectable evidence. Don't claim a Google feature based on ordinary web search. Use an actual dated feature capture or mark it Unverified. Report only what the inspected sample supports.

| Family | Check and report | Evidence basis |
|---|---|---|
| Intent and coverage | State the reader's task, evidence for it and where the page succeeds or fails. Compare the actual formats, omissions and useful alternatives in the sample. Mixed results can support several tasks. Don't require copying the dominant format. | Government Digital Service, Service Manual, Researching users and their needs; Google Search Central, Creating helpful, reliable, people-first content. |
| Title and main heading | Inspect the served title and prominent visible heading. Does each identify the actual page and distinguish it from siblings? Flag misleading promises, stuffing or boilerplate, not identical title/H1 wording or a character count. | Google Search Central, Influencing your title links in search results describes multiple title sources and width-dependent truncation, not a mandatory single-H1 ranking rule. |
| Description | Check whether the description gives a readable, page-specific preview. Check it against the actual content; don't grade exact-match keywords or fixed length. Distinguish the HTML description from the displayed snippet. | Google Search Central, Control your snippets in search results: snippets are query-dependent, primarily drawn from page content, and sometimes use the meta description. |
| Headings, answers and follow-ups | Do headings identify topic or purpose? Where the task needs a quick answer, put it before supporting detail, without removing conditions that make it true. Add a FAQ only for evidenced follow-ups; sections needn't all be questions or stand-alone chunks. | W3C, Understanding SC 2.4.6: Headings and Labels; Nielsen Norman Group, Inverted Pyramid: Writing for Comprehension. These are accessibility and reading considerations, not citation predictors. |
| Original value, specificity and sourcing | Quote the distinctive evidence: original measurement, first-hand observation, reproducible example, useful synthesis or independently sourced correction. Where there is none in the material inspected, name the reader need still unmet. Verify quantitative claims against their source; don't invent a statistic per section or generalize to all other pages. | Google Search Central, Creating helpful, reliable, people-first content. “Information gain” here names this house comparison, not a known ranking score. |
| Authorship, experience and risk | Is it clear who is responsible where readers would expect that? Inspect linked bios, relevant expertise, review and sourcing; request evidence when unclear. For health, financial or safety decisions, verify consequential advice rather than awarding points for a byline, LinkedIn URL or screenshot. | Google Search Central, Creating helpful, reliable, people-first content; E-E-A-T isn't a specific ranking factor. |
| Currency | Compare the specific price, version, claim or policy to its current primary source. Document the discrepancy, date and affected decision; don't change a publication date just to look fresh. | Google Search Central, Influence your byline dates in Google Search; Google Search Central, Creating helpful, reliable, people-first content. |
| Internal links | Check that links to useful evidence and related tasks work and have understandable, contextual anchors. Check whether important pages have an incoming link. | Google Search Central, Link best practices for Google explicitly rejects an ideal number of links. |
| Structured data | For an applicable search feature check its actual property definitions and agreement with visible content. Article properties such as author and dates are recommended where applicable, not required for all articles. | Google Search Central, Article structured data, Google Search Central, General structured data guidelines and Google Search Central, Structured data markup that Google Search supports. |
| Deployment and AI visibility | For public traffic check served metadata, canonical, index/snippet controls and whether the intended content renders. Source-file validation isn't a live check. Don't prescribe special markup, phrasing or chunking; absence from an answer isn't a diagnosis. Distinguish a captured answer, impressions, referred visits and conversions. | Search Console Help, URL Inspection tool (9012289), Google Search Central, AI features and your website, Google Search Central, Optimizing your website for generative AI features on Google Search. |
| Search demand | If quantitative demand is needed, use an authorized connection or export, recording market and definition. Don't treat paid-search competition or volume as likelihood of ranking or a forecast of visits. | Google Ads Help, About Keyword Planner forecasts (3022575). |

## Examples

- “Your article needs ten internal links” → “The instructions require a separate eligibility form, but the page gives readers no link to it.”
- “No original research; Critical” → “The three guides inspected omit cancellation fees. Your page promises a cost comparison; cite the current contract or narrow the promise.”

## Checklist

House report format: for each applicable family record the observed excerpt/URL, source, consequence, fix and priority; mark a blocked comparison Unverified with the needed evidence. Prioritize harmful inaccuracies and blocked reader tasks over polish, not by counting missing fields. Save a requested audit as `seo-audit-[slug]-[YYYY-MM-DD].md`; for an explicit GEO request keep its scoped report shape.

## References

Rule-level sources are inline. Diagnose technical issues separately, verify current feature availability against dated first-party notices, and use actual answer captures for AI visibility claims.
