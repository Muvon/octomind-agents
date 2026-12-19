---
name: seo-local
title: "Local SEO and Google Business Profile"
description: "Audits and plans local search: Google Business Profile eligibility and completeness, NAP consistency, citations, reviews, location pages, markup."
license: Apache-2.0
compatibility: "Public evidence works without access. Profile edits and insights need the owner's Business Profile access; this skill never edits a profile."
capabilities: websearch webfetch
rules:
  - match((?i)\b(local\s+seo|local\s+pack|map\s+pack|3-?pack|local\s+search|local\s+ranking)\b)
  - match((?i)\b(google\s+(business|my\s+business)\s+profile|gbp|gmb)\b)
  - match((?i)\b(nap\s+consistency|citations?\s+(audit|building|cleanup)|business\s+listings?)\b)
  - match((?i)\bnear\s+me\b)
  - match((?i)\b(google\s+)?reviews?\b[^.!?\n]{0,40}\b(ranking|local|profile|get\s+more)\b)
  - match((?i)\bget\s+more\s+(google\s+)?reviews\b)
---

## Overview

Audit Google Business Profile eligibility, local listings, reviews and location pages. Return dated evidence and proposed fixes; don't edit profiles, change listings or contact customers.

## Mental model

Business Profile Help, Tips to improve your local ranking on Google (7091) names relevance, distance and prominence; reviews and links can contribute, and businesses cannot pay Google for better local placement. This is not a formula for predicting a position.

## Rules

| Family | What to check | Basis and boundary |
|---|---|---|
| Eligibility | Check the real location, signage and whether customers are received there. A rented mailing address where the business doesn't operate isn't eligible. A co-working office needs clear signage, customer reception and the business's own staff during business hours. | Business Profile Help, Guidelines for representing your business on Google (3038177). If staffing isn't publicly verifiable, request owner evidence rather than declaring a violation. |
| Service area and multiple sites | A service-area business that doesn't receive customers at its address should hide it; distinguish a staffed hybrid storefront. Separate service locations with separate staff and service areas may have separate profiles. Google describes about two hours' driving as a general boundary and allows exceptions. | Business Profile Help, Guidelines for representing your business on Google (3038177). Don't expose a hidden home address in the report or suggest publishing it for consistency. |
| Profile details | Compare the real-world name, most specific applicable categories, services, ordinary and special hours, location phone or website, photos and applicable attributes against the business's own evidence. Flag added slogans or location keywords only if not part of its real-world name. | Business Profile Help, Guidelines for representing your business on Google (3038177); Business Profile Help, Tips to improve your local ranking on Google (7091). Don't require every optional field. |
| Listing consistency | Verify name, public address and phone with the owner or current primary records. Compare the website, profile and relevant directories; show both records, date and customer consequence for a mismatch or duplicate. | House reconciliation method applying Google's Business Profile Help, Guidelines for representing your business on Google (3038177), not a citation-count target. A working abbreviation isn't itself a defect. |
| Reviews | Check the invitation and selection process, not just star counts. Flag incentives, selective solicitation of positive reviews, discouraging negatives, conflicts of interest and multiple-account manipulation. A burst is an observation, not proof of misconduct. | Google Maps user-contributed content policy, Prohibited and restricted content (7400114). For neutral links or QR codes for genuine customers and helpful replies, see Business Profile Help, Tips to get more reviews (3474122). Don't demand particular wording or a positive rating. |
| Location pages | Can someone find the correct service, hours and contact route for this place? Link the profile to a site representing that location. Recommend a separate page only for a distinct, evidenced need; don't manufacture city pages funneling to the same destination. | Business Profile Help, Guidelines for representing your business on Google (3038177); Google Search Central, Spam policies for Google web search. One URL per suburb is not a Google rule. |
| Markup | If pursuing Google's local business rich result, match the visible location and validate the most specific applicable type. Check required `name` and `address`, distinguish recommended fields such as hours, telephone, URL and geo; geo coordinates, when supplied, need at least five decimal places. | Google Search Central, Local business structured data; Google Search Central, Review snippet structured data. Google's local-business review and aggregate-rating recommendations are for sites collecting reviews about other businesses, not a business marking up its own testimonials. |
| Measurement | Report owner-supplied directions, calls and website clicks with their date range and definitions: “calls” counts call-button clicks, not completed calls. For pack position, record exact query, date, surface and search location; report missing captures as Unverified. Compare competitor counts only as dated observations. | Business Profile Help, Understand your Business Profile performance (9918094) and Business Profile Help, Tips to improve your local ranking on Google (7091); capture protocol is house procedure. |

## Examples

- A mobile locksmith hides its home address and serves customers on site: don't recommend showing the address to match a directory.
- A receipt offers a discount for any review: flag the incentive even if it doesn't require five stars. A jump in reviews with no evidence of such an offer calls for verification, not an accusation.

## Checklist

House reporting gate: mark each applicable family Observed or Unverified, cite the exact profile field, page, customer invitation or capture and its date, name the applicable policy and section, and order fixes by policy risk and customer impact. Distinguish an owner-only fact from a public observation.

## References

Sources are attached to the individual audit families above. Diagnose technical issues separately and verify dated spam-policy claims with the current first-party notices.
