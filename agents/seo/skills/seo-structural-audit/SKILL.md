---
name: seo-structural-audit
title: "Structural / Technical SEO Audit"
description: "Technical SEO audit: robots.txt, canonicals, sitemap, redirects, JSON-LD, Core Web Vitals, hreflang. Use when auditing the technical layer of a site."
license: Apache-2.0
compatibility: "Stack-agnostic. Requires webfetch (for HTML/JSON-LD/page response) and shell (for curl, sitemap parsing, optional Lighthouse/PSI). Optional: GSC and crawler-tool MCPs for richer signal."
rules:
  - match((?i)\b(technical|structural)\s+seo\b)
  - match((?i)\b(audit|check|review|inspect|diagnose|find|validate|analy[sz]e)\b[^.!?\n]{0,60}\b(robots\.txt|sitemap\.xml|hreflang|redirect\s+chains?|canonical\s+tags?|json-?ld|structured\s+data|schema\s+markup|indexation|raw\s+html)\b)
  - match((?i)\b(core\s+web\s+vitals|cwv)\b)
  - match((?i)\b(crawl|index|render)\w*\s+(issues?|problems?|errors?|gaps?|parity)\b)
  - semantic(diagnose technical SEO problems on this site)
  - semantic(check whether Google can crawl and index this page)
  - semantic(validate schema markup and structured data)
  - semantic(audit the technical layer for ranking blockers)
---

## Overview

Diagnose whether the intended page is accessible, renderable and eligible for its intended search feature. Return reproducible findings with fix directions; don't edit the site or draft content. Indexing, rich results and rankings are separate outcomes.

## Mental model

Google Search Essentials, “Technical requirements”, identifies three minimum conditions: Googlebot isn't blocked, the page returns HTTP 200, and it has indexable content. Even then indexing isn't guaranteed. A missing optional feature or a below-target performance metric is not an indexing blocker.

## Rules

House capture protocol: identify intended canonical URL, market, device and expected outcome. Fetch the page with GET, preserving each response status, Location and indexing headers plus terminal HTML. Read the origin's `/robots.txt`, the declared or owner-supplied sitemap and a declared sample of important URLs. Compare rendered and source HTML where needed. Fetch independent inputs together. Record time, scope, HTTP failures and missing owner access; a failed fetch by the auditor is not proof Googlebot failed.

| Family | Diagnosis and fix direction | Primary source (Google Search Central unless named) |
|---|---|---|
| Crawl and status | Evaluate the matching robots group and path, response status and actual content. Distinguish a crawl block, a real 404, a soft 404 returning 200 and a server error. An intentional removal is not a defect. | Introduction to robots.txt; How HTTP status codes, and network and DNS errors affect Google Search; Technical requirements. |
| Index controls | Inspect HTML robots and the X-Robots-Tag response header. A crawler must be able to fetch a noindex directive; disallowing crawling does not by itself keep a URL out of results. Check intent before suggesting removal of a directive. | Block Search indexing with noindex; Introduction to robots.txt. |
| Canonical and redirects | For duplicates compare declared canonical, redirect destination, sitemap and Google's selected canonical where accessible. These are signals, not orders. Trace loops, broken targets, irrelevant destinations and avoidable intermediate hops. For permanent moves prefer a direct permanent redirect to the equivalent final page. | How to specify a canonical URL; Site moves with URL changes. Don't infer an equity loss per hop. |
| Sitemap | Don't assume the file must be named sitemap.xml. Inspect the declared map or index and child maps; check sampled canonical URLs, status and whether lastmod reflects a significant change. Submission is a hint, not an indexing guarantee. | Build and submit a sitemap. |
| JavaScript and mobile parity | Compare primary text, links, directives and relevant markup between source, rendered page and mobile view. Google can index rendered HTML; JS-only content isn't itself a failure. Look for content missing after rendering or only loaded after interaction. Separate reader-browser evidence from Google's live test and its indexed copy. | JavaScript SEO basics; Mobile-first indexing best practices; Search Console Help, URL Inspection tool (9012289). |
| International and URL structure | For intended language/region variants verify language tags, self and reciprocal references, and reachable targets. Check descriptive URLs and consistent signals for equivalent paths. Parameters and separate mobile URLs aren't inherently wrong. | Tell Google about localized versions of your page; URL structure best practices; Mobile-first indexing best practices. |
| Links | Starting from the agreed entry points, test whether important pages receive crawlable internal links with meaningful text. Without a complete inventory report “no link found in this crawl”, not “orphaned site-wide”. | Link best practices for Google: at least one incoming internal link to pages you care about, no ideal link count. Don't require a pillar pattern, word position or click depth. |
| Structured data | Identify the intended feature in Google's current gallery. Check required versus recommended fields, agreement with visible content and Rich Results Test output where available. Valid markup doesn't guarantee display. Article properties are recommended where applicable; LocalBusiness/Organization self-serving review snippets are ineligible. Separate ineligible markup from evidence of fabricated reviews: US 16 CFR § 465.2 covers specified materially false reviews and testimonials, not every markup error. Missing sameAs alone doesn't establish an identity problem. | General structured data guidelines; Structured data markup that Google Search supports; Article structured data; Review snippet structured data. For FAQ and HowTo history, check Search Central's dated notices and the current structured data gallery. |
| AI and retail markup | Google AI features require no special schema. If Microsoft shopping discovery is in scope, compare applicable product, offer, price, inventory and genuine review data across visible page, rendered markup and feed. Record divergences, not a forecast of Copilot citations. | Google, AI features and your website; Microsoft Advertising, From discovery to influence: A guide to GEO, “Schema implementation” and “Real-time synchronization” (retail recommendations, not admission requirements). |
| Core Web Vitals | At the 75th percentile of page loads, the good targets are LCP ≤2.5 s, INP ≤200 ms, CLS ≤0.1. Record period, device, metric, band and whether field evidence is URL- or origin-level. Use Lighthouse lab diagnostics to investigate; don't substitute them for a missing real-user distribution. | Google Chrome team, Web Vitals; Google, About PageSpeed Insights. Grade the user impact, not indexing eligibility. |
| Index status | In Search Console, “Discovered – currently not indexed” means found but not yet crawled; “Crawled – currently not indexed” means crawled but not indexed. Neither proves thin content. Inspect the important URL, selected canonical, expected links and actual response. A site: query isn't exhaustive. | Search Console Help, Page indexing report (7440203) and URL Inspection tool (9012289); Google, site: search operator. |
| Filters and pagination | Decide which filter combinations should be discoverable before proposing crawl controls; where facets are crawlable, return 404 for empty/nonsensical combinations. For pagination, check crawlable sequential links and a unique URL and canonical for each page, not a canonical to page one. | Crawling and managing faceted navigation; Pagination, incremental page loading, and their impact on Google Search. |
| Crawl load and logs | Investigate budget on large, rapidly changing sites or extensive discovery backlogs. Use Crawl Stats and owner logs to compare request types, response codes and affected inventory. Verify bots by published IP ranges or reverse-then-forward DNS; a user-agent string alone is not proof. | Large site's guide to managing crawl budget; Verifying Googlebot and other Google crawlers; Search Console Help, Crawl Stats report (9679690). |

## Examples

- Source HTML lacks the product price, but the indexed mobile render contains the correct price: don't diagnose a rendering block from source alone.
- A moved product redirects directly to the equivalent product; a second redirects in a loop. Report the loop with each status and destination, not an arbitrary hop penalty.

## Checklist

House report gate: mark each applicable family verified or Unverified, identify the exact header, URL, rendered passage, report field or measured metric, the expected state, consequence and smallest fix. Reserve Critical for a demonstrated blocker or material harm to an intended experience, not every optional warning. Name the missing access or next test. Group findings by severity and list strengths, unverified checks and structural details separately; save as `seo-audit-[slug]-[YYYY-MM-DD].md`.

## References

Treat a site move, a template-wide issue and an observed traffic loss as distinct scopes. Consult the named source for the feature or crawler being audited rather than generalizing Google behavior to all engines.
