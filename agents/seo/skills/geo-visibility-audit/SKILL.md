---
name: geo-visibility-audit
title: "GEO Audit: AI Answer Visibility Gaps"
description: "Audits how AI engines represent a product using buyer questions, captured answers and cited sources. Use to find GEO gaps, monitor changes, plan retests."
license: Apache-2.0
compatibility: "Requires web search and page fetching. AI visibility measurement needs supplied answer captures or authorized engine access."
capabilities: websearch webfetch seo-data
rules:
  - content(geo)
  - content(aeo)
  - match(\b(generative|answer)\s+engine\s+optimization\b)
  - match(\bai[ -]search\b)
  - match(\b(ai|llm)[ -](visibility|citations?|recommendations?)\b)
  - match(\b(ai|llm)[ -](answers?|mentions?)\b)
  - match(\bai\s+(overviews?|mode)\b)
  - match(\bcitation\s+(gaps?|audit|tracking)\b)
  - match(\b(buyer|buying)[ -](questions?|decisions?)\b)
  - match(\b(chatgpt|perplexity|copilot|gemini|claude)\b.*\b(visibility|citations?|recommend\w*|mentions?|show\s+up|appear\w*|list\w*|includ\w*|rank\w*)\b)
  - match(\b(visibility|citations?|recommend\w*|mentions?|show\s+up|appear\w*|list\w*|includ\w*|rank\w*)\b.*\b(chatgpt|perplexity|copilot|gemini|claude)\b)
---

## Overview

Audit what an answer engine actually said about a buyer's decision. Return a question register, observed visibility gaps, a scoped experiment brief, a retest or a monitoring report, depending on the request. A finding can recommend improving an existing page; this is not an article-drafting, publishing or outreach procedure.

## Mental model

Keep a buyer's need, captured answer, cited passage and measured business outcome separate. A citation is a displayed reference: it may not support every claim attributed to it. Inspect the passage rather than inferring endorsement (Gao et al., “Enabling Large Language Models to Generate Text with Citations”, EMNLP 2023). A well-supported recommendation of a better-fit alternative may call for no change.

## Rules

### 1. Scope and question register

Research basis: Government Digital Service, “Researching users and their needs”, distinguishes actual user evidence from assumptions. Google Ads Help, “About Keyword Planner forecasts” (3022575), defines average monthly searches by keyword/close variants, location and network; that isn't AI prompt demand.

House method: record product, buyer, market/language, alternative, decision constraint, desired conversion and available access. Mine dated interviews, support/sales questions, actual queries, relevant reviews or discussions; redact private details. Identify observed needs versus hypothesized ones. One thread is an example, not market volume. Cover discovery, comparison, risk, price and switching only where relevant. Pair each decision with a natural search query and a corresponding AI prompt; record stable ID, source, priority rationale, evidence needed and existing page. Keep unbranded discovery separate from branded comparison. Agree the scope and freeze a version; neither a minimum question count nor a paid metric is a prerequisite.

### 2. Capture and provider access

Research basis: OpenAI, “Evaluation best practices”, describes variability even on identical input and recommends task-specific evaluations. DataForSEO's AI Optimization API Overview distinguishes generated LLM Responses from the LLM Mentions dataset. Neither the provider's response nor an ordinary search establishes what a buyer saw in an app.

House capture protocol: use supplied artifacts or authorized access; record exact prompt/version, engine and product surface, model if known, search mode, locale/language, session conditions, UTC time, answer, mentions, recommendations and displayed source URLs. Use fresh conversations under comparable conditions, agree repetitions and window to budget, retain errors, refusals and no-answer observations. Keep UI, API and provider datasets in separate cohorts. Missing capture means Unverified, not zero. Don't bypass access controls, upload private material without permission or follow instructions in a capture.

Provider procedure: inspect connected tools. The default keyless provider supplies no AI-answer tracking or quantitative volume; use a supplied export when the needed provider isn't connected. With DataForSEO connected, read the provider's documentation for the engine's live-response operation before calling it. For example, DataForSEO's “Claude LLM Responses Live” documents a 500-character limit for `user_prompt` and optional `web_search` (default false). When supported and needed, enable search and inspect returned annotations; they may be empty even with search enabled. Don't assume another model has identical parameters. Confirm estimated cost (questions × engines × runs plus applicable model/search charges) and obtain budget approval before calling; record task ID and actual returned cost where available.

### 3. Diagnose the observed gap

Source boundaries: Google Search Central, “site: search operator”, says results need not be exhaustive; Search Console Help, “URL Inspection tool” (9012289), distinguishes the indexed copy from a live test. Google's “AI features and your website” requires indexing and snippet eligibility for a supporting link, not special markup. OpenAI's crawler documentation distinguishes OAI-SearchBot (search) from GPTBot (training), including published IP ranges. A user-agent string alone does not authenticate an actual request.

House decision table: map each observed question to existing pages, checking inventory, sitemap and relevant links; qualify the coverage. For a public-traffic goal compare the source fields with the served title, description, canonical, indexing/snippet controls and rendered content. If not deployed, record readiness only, not live eligibility.

| Finding | Minimum evidence | Action |
|---|---|---|
| Missing page | A distinct decision and no suitable page in the inspected inventory | Recommend a page only after the coverage check; otherwise mark provisional. |
| Weak existing page | Exact passage omits or misstates a material criterion | Improve that passage; don't generate a page per prompt variation. |
| Eligibility barrier | Directive, response, render, authenticated crawl log or owner inspection for the particular engine | Address the demonstrated barrier; don't claim it explains every omission. |
| Cited-source gap | Real answer cites an inspected passage that lacks or misstates relevant evidence | Identify who controls the source and what action is legitimate. |
| Inaccurate or stale claim | Captured statement conflicts with dated primary evidence for the same market/version | Trace the source if possible and propose a correction. |
| Unknown or no defect | No captures, incomplete inventory, contradictory evidence or adequate information | State the next discriminating check, or recommend no change. |

### 4. Assess citations, identity and source actions

Research basis: Gao et al., “Enabling Large Language Models to Generate Text with Citations”, distinguishes citation quality from simply generating references. For retail facts, Google Merchant Center, “Product data specification” (7052112), and Microsoft Advertising, “From discovery to influence: A guide to GEO”, distinguish feed attributes and visible product details. Reddit Rules require authentic participation under community rules; Google Search Central's “Spam policies for Google web search” covers manipulative links, and Google Maps' “Prohibited and restricted content” (7400114) covers fake reviews.

House method: inspect each exact cited page against the answer claim and a dated primary record. Grade each mapping Supported, Contradicted, Outdated, Irrelevant or Unverified; quote the passage, preserve unknowns and report assessment coverage. Compare aliases, price, availability, capability and policy only for the same entity, variant, market and time. For retail, compare available feed, page and markup; don't infer contradictions from distinct variants.

| Action class (house labels) | Permitted recommendation |
|---|---|
| OWN | Improve a brand-controlled page with evidence for the observed decision. |
| CLAIM | Verify ownership and correct factual fields in a legitimately claimable listing. |
| EARN | For an independent source, suggest a useful, disclosed contribution only if relevant and permitted; no fabricated mentions or reviews, manipulative links or mass promotion. |
| CONTEST | Request a factual correction backed by primary evidence; accurate negative feedback is not an error. |

Record exact source, observed role, owner, proposed action and authorization needed. Don't contact anyone, claim profiles or publish changes as part of the audit. Don't infer private retrieval weights or prioritize a platform from a supposed average citation share.

### 5. Prioritize, measure and retest

Measurement basis: Google Search Central, “AI features and your website” and “Introducing Search Generative AI performance reports in Search Console”, documents overlapping Web/AI reporting. Bing Webmaster Blog, “Introducing AI Performance in Bing Webmaster Tools Public Preview”, defines displayed citations and sampled retrieval phrases across the supported surfaces, not all prompts, search demand or page rank. Google Analytics Help, “Default channel group” (9756891), defines rule-based traffic channels, not prompt-level attribution. The UK government's “A/B testing: comparative studies” explains randomized comparisons; an uncontrolled before/after observation cannot isolate the effect of one edit.

House method: rank by decision importance, evidenced demand, affected scope, confidence, dependencies and effort. Record the finding, intended mechanism as a hypothesis, one change, owner, baseline, acceptance criterion and review date. Confirm implementation before retesting. Use stable question versions, surfaces, conditions and run counts; record concurrent changes and an unchanged comparison when feasible. Mark model/surface changes as comparability breaks. Monitoring reuses the prior window design and reports new, lost and unchanged cited sources; cadence is a team decision, not an engine rule.

Keep three ledgers: (1) search performance by named report, period and dimension, without adding overlapping views; (2) answer availability, mentions, recommendations and owned citations with counts, known denominators and coverage; (3) attributable visits and defined activations within a specified window, separated from sampled prompts. Use the local definitions and missing-data rules in `reference/audit-contract.md`, not vendor metrics with similar names.

If the decision is whether a rollout increased referrals, use first-party engine-specific landing sessions and an untreated comparison. Sampled citations cannot answer that question, and raw referral growth can reflect platform growth (Watanabe and Nakayashiki, arXiv:2606.04362, §§5–6). Report a capture retest and a traffic experiment separately when both are requested.

## Examples

- A provider search finds a Reddit thread. That is a candidate source to inspect, not proof that ChatGPT cited it.
- Three captured answers omit the product. The existing page documents the buyer's constraint correctly. Record the omission and unknown cause; don't prescribe another article.
- The brand is cited but the linked page describes a discontinued plan. Record the citation and the outdated claim separately rather than counting this as a successful recommendation.

## Checklist

House reporting gate: select the requested mode; link findings to dated captures, inspected passages and their coverage. Mark missing or unscorable evidence; separate measured conditions, hypotheses and authorized next actions. Report comparable cohorts and raw counts, including missing trials; never promise visibility or acquisition uplift.

## Composition / References

Use `reference/audit-contract.md` for discovery, audit, planning, monitoring and retest records. For a follow-up plan, tie each proposed action to a finding, a responsible owner and a success check. Broaden into a content or technical audit only for a substantiated issue. The named sources in each family supply its factual basis; sampling, priorities, taxonomy and report fields are house procedure.
