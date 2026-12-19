---
name: content-geo
title: "AI Search Optimization: GEO and AEO for AI Citations"
description: "Prepares website copy for AI search with sourced answers, clear authorship and visible evidence. Use when writing pages intended to be cited."
license: Apache-2.0
compatibility: "Network access for current engine documentation and public-page checks."
rules:
  - match((?i)\b(write|draft|rewrite|edit)\b[^.!?\n]{0,60}\b(seo|geo|aeo)\b)
  - match((?i)\b(rank|ranking)\s+(in|on)\s+(google|search|serps?)\b)
  - match((?i)\bschema\.org\b)
  - match((?i)\bmeta\s+(description|title|tags?)\b)
  - match((?i)\bserps?\b)
  - match((?i)\bai\s+overview\b)
  - match((?i)\b(llm|ai)\s+citation\b)
  - match((?i)\bgenerative\s+engine\s+optimization\b)
  - match((?i)\b(aeo|answer engine optimization)\b) match((?i)\b(?:draft|rewrite|write|edit)(?:\s+(?:a|an|the|this|my|our|your|new|existing|eligible|landing|pricing|product|help|support|site|web|website|aeo|question[ -]led))*\s+(?:web[ -]?pages?|pages?|articles?|blog[ -]?posts?|tldrs?|leads?)\b)
  - match((?i)\bsearch\s+engine\s+optimization\b)
  - semantic(optimize this page so ChatGPT and Perplexity quote it)
  - semantic(rewrite this landing page for search engines and answer engines)
---

## Overview

Prepare a public page to answer a searcher's question and be eligible for citation. Separate what the publisher can verify (access, content, markup) from what only the engine or an observed answer can establish (appearance, attribution). Eligibility is not a promise of inclusion.

## Mental model

Google's AI features guide says AI Overviews and AI Mode may use query fan-out; a supporting page must be indexed and eligible for a snippet. This describes Google, not a universal retrieval algorithm. The GEO benchmark and C-SEO Bench tested changes to source visibility under experimental conditions. Neither establishes an expected lift for this page, engine, or audience.

## Rules

### Keep eligibility separate from writing quality

Google's AI Features and Your Website distinguishes indexing and snippet eligibility from actual selection. Keep the important answer in visible text. If the publisher asks why a page was not cited, report only what the evidence shows. A draft cannot establish crawler access, publisher opt-in, or appearance in an answer. Flag technical questions for a separate site check; do not change crawler or training permissions as part of writing.

### Write a passage worth citing

- Original contribution and ownership: Google's people-first questions ask whether the page adds original reporting or analysis, demonstrates relevant experience, and makes authorship clear. Name the contribution, link the evidence, and identify who did the work. If nobody tested the product, attribute published specs instead of claiming a test.
- Question-led passages: Nielsen Norman Group's scanning guidance supports putting important information early and using descriptive headings. House application: open a section meant to answer a question with the answer and its material condition; make it understandable in isolation. Follow with method, evidence, exceptions and related decisions where useful. A short web post may need only the answer and its proof. In a longer article, apply this to sections that answer distinct questions without repeating the same lead or forcing narrative sections into fragments.
- Guarded AEO rewrite: where the brief marks a web page eligible and its primary intent is a question, try a matching question title and a standalone two-to-three-sentence lead. Name the subject in the opener, answer directly, and keep the decisive condition and support in the passage. Leave protected or holdout pages untouched; return the proposed title, lead and supporting evidence for review. This format was one component of the Glasp referral bundle (Watanabe and Nakayashiki, arXiv:2606.04362, §§4, 7); it was not tested alone. Use this for web pages, not as a template for social posts.
- Evidence and comparisons: Google's review guidance recommends decision factors, firsthand evidence where claimed, quantitative comparisons where relevant, and benefits and drawbacks. Attribute figures and quotes to their actual sources; date volatile prices and state who each option suits. For US commercial endorsements, check for material connections under the FTC Endorsement Guides. A quote, statistic, or disclosure is not a citation tactic with a guaranteed payoff.
- Freshness and duplication: update facts when they change, not dates to create an appearance of freshness (people-first questions). Group closely related questions if the reader can finish one task on the page. Check Google's spam definitions for scaled content abuse, site reputation abuse and cloaking: assess the purpose and actual content, not merely page count, AI use, or presence of a third-party author.
- Structured data: Google's AI guide does not require special AI markup. For a supported rich result, follow its type-specific requirements and structured-data policies: use accurate, visible facts and validate the markup; eligibility does not guarantee display. In particular, check the self-serving review restriction for Organization and LocalBusiness. Do not promise FAQ, HowTo, or review features on the basis of valid syntax alone.

### Describe visibility only when there is evidence

A saved answer that links to the page supports a citation claim for that prompt, surface and date. A brand mention without a link is a different observation. When citing publisher analytics, name the report, metric, window and coverage: Google Search Console and Bing AI Performance describe their own surfaces, not all AI traffic or conversions. If nothing was measured, say so rather than reporting zero.

## Examples

Hypothetical question: “How long does a full reindex take?” Prefer “On our 40 GB test index, it took 18 minutes on 8 vCPUs” to “Reindexing is fast” only if the test record supports that sentence. Then give the version and conditions; do not generalize the timing to every index.

Guarded rewrite: change “A Complete Guide to Reindexing” to “How long does a full reindex take?” only if timing is the page's main intent and the brief permits the edit. In the lead, retain the measured test conditions; in the article, keep the method and failure cases. A protected page keeps its existing title and lead.

One captured answer names a brand but links to a retailer. Record a brand mention and a retailer citation, not a citation to the brand's site.

## Checklist

- [ ] Copy-readiness findings distinguished from unverified access or citation claims.
- [ ] Direct-answer sections preserve conditions, sources and authorship.
- [ ] Markup and visible content agree; no ranking or AI citation guarantee.
- [ ] Answer captures, publisher reports and referrals are reported as different observations; missing evidence is named.
