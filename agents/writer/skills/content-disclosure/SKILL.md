---
name: content-disclosure
title: "Content Disclosure: Paid Partnership and AI Labels"
description: "Paid-partnership and AI-content disclosure rules per platform and jurisdiction: FTC, YouTube, TikTok, Meta, EU AI Act, New York. Use before publishing."
license: Apache-2.0
compatibility: "Stack-agnostic."
rules:
  - content(disclosure)
  - content(disclose)
  - content(sponsored)
  - content(paid partnership)
  - content(altered content)
  - content(ai label)
  - content(ai-generated)
  - match((?i)\b(FTC|endorsement guides?)\b)
  - match((?i)\bAI Act\b)
  - match((?i)\bsynthetic (content|performer|media)\b)
  - match((?i)\b(label|tag|mark)\w*\s+(this|my|the)?\s*(video|post|ad|content)\s+as\s+(ai|sponsored|an ad)\b)
  - content(brand deal)
  - content(affiliate)
  - semantic(do I need to disclose that this video is AI generated)
  - semantic(how do I label a sponsored post)
---

## Overview

Check commercial relationships and AI provenance separately, for each placement. A product-review article can need an affiliate disclosure without using any AI; an unpaid article on a matter of public interest can raise an AI transparency question without endorsing a product.

## Mental model

Start with where the piece will appear, which law applies, who paid or supplied anything, what was generated or altered, and who takes editorial responsibility. A website article, an embedded video and an ad promoting the article are separate placements. The rows below are a starting set, not a worldwide clearance.

## Rules

### Commercial relationships: articles and related placements

| Trigger | Action and primary basis |
|---|---|
| US endorsement with a material connection the audience would not reasonably expect | Disclose a connection that could affect the endorsement's weight or credibility (money, free goods, employment, personal or family ties). Make it hard to miss and clear in the language of the endorsement. For an affiliate review, explain the commission with the recommendation, not just on an About page; for a long piece, ensure a reader who reaches the link can see what the relationship is. 16 CFR § 255.5(a), (b)(11): affiliate blog example; FTC, Disclosures 101 for Social Media Influencers. |
| Video or live endorsement under US guidance | Disclose in the video, not just the description. The FTC recommends both sound and text for video and periodic repetition on a livestream. Use clear words such as “ad” or “sponsored” when accurate; don't assume a platform control alone is enough. FTC, Disclosures 101 for Social Media Influencers, “How to Disclose”. |
| Testimonials or insider reviews in US commerce | Don't create a testimonial that materially misrepresents the reviewer's existence, experience or use; an AI avatar isn't evidence of a real customer. Check the specific prohibitions and material-connection rules for insider reviews. 16 CFR Part 465, §§ 465.2 and 465.5; FTC, The Consumer Reviews and Testimonials Rule: Questions and Answers (civil penalties for knowing violations). |
| YouTube branded content | Select the paid promotion option in the video details for covered paid placements, sponsorships or endorsements. YouTube displays a disclosure at the start; separately satisfy applicable law. YouTube Help, Add paid product placements, sponsorships & endorsements (154235). |
| TikTok commercial post | Distinguish promotion of the creator's own brand (“Promotional content”) from a third-party paid partnership (“Paid partnership”). Direct Post video fields are `brand_organic_toggle` and `brand_content_toggle` respectively. Branded content cannot be set to private; an unaudited API client is limited to private posting. Don't claim that path can complete a public branded launch. TikTok for Developers, Content Sharing Guidelines and Content Posting API: Direct Post. |
| Instagram organic branded content | Use the paid partnership label to tag the partner, following the account eligibility and tag-approval instructions. Don't promise that the partner's name is already visible. Instagram Help Center, How to use the paid partnership label to tag organic branded content (1109894795810258). |

### AI assistance and synthetic media

| Trigger | Action and primary basis |
|---|---|
| EU AI Act: text published to inform the public on matters of public interest | For an in-scope deployer using AI to generate or manipulate that text, disclose the artificial generation or manipulation unless it received human review or editorial control and a natural or legal person holds editorial responsibility for publication. The article also excepts specified uses authorised by law concerning criminal offences. This is not a requirement to label every AI-assisted blog. Article 50 applies from 2 August 2026. If disclosure applies, give clear, distinguishable and accessible information by first exposure. Article 50(4)–(5), European Commission AI Act Service Desk; European Commission, Guidelines on transparency obligations for providers and deployers of certain AI systems. |
| EU AI Act: deepfake image, audio or video | For an in-scope deployer, disclose artificial generation or manipulation of a deepfake, not just any illustration. For evidently artistic, creative, satirical, fictional or analogous work, adapt the manner of disclosure so it does not hamper enjoyment; this is not a blanket exemption. For a deepfake, check whether the generated or altered depiction resembles an existing person, object, place, entity or event and would falsely appear authentic. The separate provider duty to mark certain outputs in machine-readable form is not a substitute for the deployer’s notice. Under Regulation (EU) 2026/1744, the Article 50(2) provider compliance deadline for systems placed on the market before 2 August 2026 was 2 December 2026; this is not a grace period for Article 50(4) disclosures. Article 50(2), (4)–(5); European Commission, Quick Facts: Transparency Rules for AI Systems and Code of Practice on Transparency of AI-Generated Content FAQ. |
| New York ad with a synthetic performer | A covered business creating an ad with actual knowledge must disclose the synthetic performer conspicuously in the ad. The definition concerns a digital human performance not recognizable as an identifiable natural performer. Check the exceptions for ads for expressive works consistent with the work, audio ads, and AI used solely to translate a human performer. Distinguish the ad creator from a medium that merely disseminates the ad. Effective 9 June 2026; civil penalties are $1,000 for a first violation and $5,000 for each subsequent violation. NY General Business Law § 396-b(1), (3), (4), (7), (8). |
| California: AI system providers and platforms | The California AI Transparency Act became operative on 2 August 2026. Covered providers must offer the option of a visible or audible AI disclosure for generated or altered image, video or audio and include the required latent disclosure. From 1 January 2027, defined large online platforms and GenAI system hosting platforms have separate provenance and hosting duties. Identify the regulated actor before applying these provisions; using a generated illustration is not, by itself, a general duty under this Act to label every article. California Business and Professions Code §§ 22757.1, 22757.3, 22757.3.1, 22757.3.2 and 22757.6. |
| YouTube upload | Use Studio's AI disclosure for covered realistic generated or altered depictions: e.g. making a real person say something they did not, changing a real event, or depicting a realistic scene that never occurred. YouTube also lists AI music that is the main focus. Clearly unrealistic visuals, minor edits and script assistance alone are among its non-required examples; check the actual asset, not just its script. Other non-required examples include audio repair and cloning your own voice for a voice-over. YouTube Help, Disclosing use of GenAI content (14328491). |
| TikTok organic or ad | TikTok requires labeling realistic AI-generated content; Direct Post's `is_aigc` sets the creator AI label. Ads Manager separately lists a mandatory disclaimer for fully AI-generated or significantly AI-modified media. TikTok Help, About AI-generated content; Content Posting API: Direct Post; About ad disclaimers in TikTok Ads Manager. |
| Meta organic or ad | For organic photorealistic video or realistic-sounding audio digitally created or altered, use Meta's disclosure tool; detection from metadata isn't a substitute. Instagram's publishing API accepts `is_ai_generated` on the media container; for a carousel, set it on the parent, not children. For ads, distinguish the platform's “AI info” label and detection rollout from any advertiser-side duty for a particular ad. Meta, How Meta Is Preparing for the 2026 US Midterm Elections (organic disclosure section); Instagram Platform, Content Publishing (AI Content); Meta, Expanding GenAI Transparency for Meta’s Ads Products. |

### House publication gate

For each placement, record the relationship (or none), affected text or media, applicable rule, reader-visible wording and any required setting. If relying on the EU editorial exception, record who reviewed or controlled the text and who is responsible for publication; the log format is house practice, not prescribed by Article 50. Reopen the official policy or statute for the destination before launch, especially if the jurisdiction or format is not listed. If a required label cannot be applied, leave the placement unpublished and identify the missing action. Don't infer either presence or absence of a visible label from an export tool or file metadata.

## Examples

- Affiliate review: if the site earns a commission, “We earn a commission if you buy through the links in this review” next to the recommendation explains more than “affiliate.” This illustrates the US endorsement row, not mandatory wording.
- AI-assisted public-interest article: a named byline alone does not establish that review or editorial control occurred. Verify both parts of the Article 50(4) exception or provide the required notice.
- Sponsored YouTube video with a clearly cartoon mascot and no other AI trigger: use the paid promotion setting; the unrealistic cartoon alone does not trigger the realistic-content label. Don't transfer either conclusion to a different upload.

## Checklist

- Relationship and actual experience checked? Disclosure visible with the endorsement in the relevant medium?
- Text, images, voice, footage and music considered separately against the applicable rule?
- Is any claimed exception supported? Are required settings and reader-facing notices both accounted for?
- Any unverified placement or jurisdiction identified rather than marked cleared?

## References

The primary text or platform policy appears in each decision row. House records and hold decisions are workflow safeguards; they're not statutory duties or a guarantee of legal clearance.
