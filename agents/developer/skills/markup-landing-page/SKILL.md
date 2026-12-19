---
name: markup-landing-page
title: "Landing Page Craft: UI, Conversion, and System Patterns"
description: "Build lightweight landing pages: dark/light theming via CSS variables, section anatomy, conversion copy, SEO and JSON-LD. Use when drafting a landing page."
license: Apache-2.0
compatibility: "Any HTML/CSS stack. The published-preview check requires Python 3 and network access to the public page and its image."
rules:
  - content(landing page)
  - content(landing-page)
  - content(marketing site)
  - match((?i)\b(?:website|webpage|web page|blog post|article|homepage|github pages|published (?:page|url))\b) match((?i)\b(?:open\s?graph|og:image|og (?:card|image|tags)|link[- ]preview|social[- ]preview|share card)\b)
  - content(product page)
  - match(\blanding\s+page\b)
  - match(\bbuild.*landing\b)
  - match(\bdesign.*landing\b)
  - match(\bproduct\s+page\b)
  - match(\bmarketing\s+site\b)
  - match(\bhero\s+section\b)
  - match(\bpricing\s+page\b)
---

## Overview

Build for one stated visitor decision: buy, try, book, register or investigate. Use the approved visual direction; the software sales page below is a worked example, not a template for every brand.

Keep copy aligned with the approved brand voice; this skill owns structure, the design system and conversion mechanics.

## Tech Stack Baseline

Keep the site's existing stack. Serve the offer, proof and CTA in the initial HTML; hydrate only interactions that need it.

Recommended: SvelteKit + adapter-static (or Astro) for prerendered HTML (supports static HTML with little client JavaScript); plain CSS custom properties + `prefers-color-scheme` for free theming; system font stack `system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif` (zero font load, native feel); TypeScript in `<script>`; Vite; Cloudflare Pages or Vercel (static + edge functions).

Don't introduce a framework or animation library for a single reveal. If display type is essential to the direction, subset the licensed font, provide a metrically suitable fallback and check layout shift.

## Design System (Single Source of Truth)

All tokens live in one CSS file as `:root` custom properties read via `var(--token)`; hardcoded colors, spacing or radii in components are a smell.

### Color tokens

```css
:root {
  /* Example palette; replace with the approved direction. */
  --white: #ffffff;
  --gray-50: #fbfbfd;
  --gray-100: #f5f5f7;
  --gray-200: #e8e8ed;
  --gray-300: #d2d2d7;
  --gray-400: #aeaeb2;
  --gray-500: #86868b;
  --gray-600: #6e6e73;
  --gray-700: #48484a;
  --gray-800: #3a3a3c;
  --gray-900: #1d1d1f;

  /* Brand accent — ONE primary, use shades */
  --accent-50:  #eef2ff;
  --accent-100: #dbe4ff;
  --accent-200: #bfcfff;
  --accent-400: #6d8aff;
  --accent-500: #3451d1;  /* primary — buttons, links */
  --accent-600: #293fa4;  /* hover */

  /* Semantic — what components reference */
  --bg: var(--white);
  --bg-muted: var(--gray-100);
  --card-bg: var(--white);
  --text-primary: var(--gray-900);
  --text-secondary: var(--gray-600);
  --text-muted: var(--gray-600);
  --border: var(--gray-200);
  --border-light: var(--gray-100);
  --on-accent: #ffffff;  /* pair with the fill, not the page */
  --nav-bg: rgba(255, 255, 255, 0.72);

  --green-500: #30d158;  /* privacy/security trust signals */
}
```

### Typography, spacing (8px base), effects

```css
:root {
  --font-sans: system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI',
               Roboto, 'Helvetica Neue', Arial, sans-serif;
  --font-mono: 'SF Mono', SFMono-Regular, ui-monospace, 'Cascadia Code', Menlo, monospace;

  --text-xs: 0.75rem;  --text-sm: 0.875rem;  --text-base: 1rem;  --text-lg: 1.125rem;
  --text-xl: 1.25rem;  --text-2xl: 1.5rem;    --text-3xl: 2rem;   --text-4xl: 2.5rem;

  --space-1: 0.25rem;  --space-2: 0.5rem;  --space-3: 0.75rem;  --space-4: 1rem;
  --space-5: 1.25rem;  --space-6: 1.5rem;  --space-8: 2rem;     --space-10: 2.5rem;
  --space-12: 3rem;    --space-16: 4rem;   --space-20: 5rem;    --space-24: 6rem;

  --radius-sm: 0.5rem;  --radius-md: 0.75rem;  --radius-lg: 1rem;  --radius-full: 9999px;
  --shadow-sm: 0 1px 2px rgba(0,0,0,0.04);
  --shadow-md: 0 4px 12px rgba(0,0,0,0.06);
  --shadow-lg: 0 12px 32px rgba(0,0,0,0.08);
  --transition: 0.2s ease;
  --nav-height: 56px;
  --max-width: 1100px;
}
```

## Automatic Dark/Light Mode

For each supported theme, define paired foreground/background tokens; keep the chosen brand direction rather than automatically inverting photographs.

```css
@media (prefers-color-scheme: dark) {
  :root {
    --bg: #000000;
    --bg-muted: #0a0a0a;
    --card-bg: #111113;
    --text-primary: #f5f5f7;
    --text-secondary: #a1a1a6;
    --text-muted: #a1a1a6;
    --border: #2a2a2e;
    --border-light: #1c1c1f;
    --nav-bg: rgba(0, 0, 0, 0.72);
    --accent-500: #a7b7ff;
    --accent-600: #bcc8ff;
    --on-accent: #14172a;
    --shadow-md: 0 4px 12px rgba(0,0,0,0.4);  /* heavier on dark */
    --shadow-lg: 0 12px 32px rgba(0,0,0,0.6);
  }
}
```

Rules:
- Never hardcode colors in components.
- Test `--on-accent` against the actual button fill in every theme and state; white on a light accent can fail.
- Test both modes; dark reveals contrast bugs. Component-specific values (e.g. a `rgba(0,0,0,0.4)` overlay) need dark overrides inside the component.
- Match the OS chrome:
  ```html
  <meta name="theme-color" content="#ffffff" media="(prefers-color-scheme: light)" />
  <meta name="theme-color" content="#000000" media="(prefers-color-scheme: dark)" />
  <meta name="color-scheme" content="light dark" />
  ```
- Shorter alternative for current browsers: `:root { color-scheme: light dark; --bg: light-dark(#fff, #000); }` (`light-dark()` is Baseline 2024).

## Section Anatomy (Top to Bottom)

Example: a downloadable software product. Select sections by the visitor's unanswered questions rather than building all fourteen. A service may need just a claim, one case, terms and booking; a launch may need one proof frame and a date.

1. Nav — fixed, ~56px; logo + 1–3 links + one accent CTA pill; `backdrop-filter: blur(20px)` on a translucent background; border/shadow appears on scroll. Mobile: smaller paddings, no hamburger unless > 5 items.

2. Hero — establish the offer and the next step.
   - Badge above headline: tiny, uppercase, muted context tag ("macOS 14+ · Apple Silicon").
   - Headline: `clamp(2.5rem, 6vw, 3.5rem)`, weight 700, letter-spacing -0.035em, line-height 1.08, `text-wrap: balance` (Baseline 2024) instead of `<br>`.
   - Subtitle: one sentence, ≤ ~30 words, `--text-lg`, `--text-secondary`, naming 2–3 features.
   - Primary CTA: accent pill, `--text-lg`, generous padding; trust line under it with trial limits ("100 free dictations · No credit card"), `--text-sm` muted.
   - Optional `brew install ...` monospace block; system requirements last, muted.
   - `min-height: calc(100svh - var(--nav-height))` (`svh` avoids the mobile URL-bar jump of `100vh`); subtle radial gradient to accent-50 at top.

3. How It Works — three cards numbered 01/02/03, headline + 1–2 sentences; card-bg, 1px border, radius-lg, padding-8; hover `translateY(-2px)` + shadow-md.

4. Modes / use cases — if the product has 3+ distinct jobs (dictation + meetings + notes), introduce them early as cards.

5. Feature deep-dives — one section per major feature, text beside visual, alternating sides: heading (`--text-4xl`, 700, letter-spacing -0.03em), 2–4 sentences, 3 accent-dot specifics, a real screenshot, demo card or stylized illustration.

6. Privacy / trust — any privacy/local/data angle gets its own section; people scroll for trust.

7. Pricing — two+ cards: yours (highlighted, "Best Value" badge) vs the alternative (cloud subscription): price (`--text-4xl`), period ("once" vs "/month"), year-2 cost line (the kicker), checkmarks (you) vs X marks (them).

8. Competitor table — feature-by-feature vs named competitors, your column on `--accent-50`, strikethrough promo prices, cost-after-2-years row in a heavier border. Use only when comparisons help the decision and the underlying terms are verifiable.

9. Stats (if applicable) — one big number ("150x realtime") with a simple you-vs-them bar chart.

10. Compatibility — pill grid of supported apps/integrations.

11. About / made by — "Built by [team] in [city]. Selectively shipped." plus company link.

12. FAQ — actual unanswered questions in `<details name="faq">`: zero JS, accessible, exclusive accordion via shared `name` (Baseline 2024). Animating open state (`::details-content` + `interpolate-size`) isn't cross-browser in 2026 — enhancement only. Cover: what it is (headline echoed differently), privacy/data, platform/requirements, free trial, pricing, how each major feature works, objections ("What if X doesn't work?"), refund/cancellation.

13. Footer CTA — same CTA and trust line under a different, summarizing headline ("Local. Fast. Yours.").

14. Footer — brand + tagline left; 3–4 columns max right (Product, Company, Legal, Connect); copyright at bottom.

## CTA Hierarchy

One primary action, zero or one secondary; equal-weight CTAs = no CTA.

1. Primary — high-contrast action in the chosen style, for the conversion goal (Download, Buy, Sign up); same label and color in Nav, Hero and Footer CTA.
2. Secondary — outline pill (accent border + text) for alternate paths (Learn more, Buy after free trial), different label.
3. Tertiary — text links, underline on hover.

Rules:
- Never two filled accent CTAs in the same viewport.
- No red, orange or yellow primary CTAs unless brand-justified — they read as warnings.
- Pill radius (9999px) is the default for software CTAs — a brand choice, not a proven conversion lever; test it if it matters.

## Conversion Patterns

- Show the price. Hidden price reads as "expensive" or "talk to sales"; complex pricing still shows a starting number.
- Compare against the alternative (subscription vs one-time, tool vs status quo, you vs named competitors) with visible math: "$49 vs $200 over 2 years".
- Specific over abstract: "150x realtime" beats "blazingly fast", "$24.50 with VEXT50" beats "Save big". Every claim should be checkable.
- Layer trust throughout: requirements badge in hero, "No credit card" in trial copy, privacy section mid-page, real screenshots, company name + jurisdiction in footer.
- Explicit trial limits: "100 dictations, 50 notes, 10 meeting recordings — no credit card" sets clearer expectations than "Try free"; measure completion rather than assuming uplift.
- Real urgency only (a verified deadline or a documented price change). Fake countdowns or deadlines kill trust, and regulators treat fake scarcity as a deceptive dark pattern.

## Copy Rules

- Headlines: outcome not feature, two lines max, verb-driven ("Capture a thought before it's gone." > "Voice notes feature."); no "revolutionary", "next-generation", "ultimate", "powerful" — use words a customer would tell a friend.
- Subtitles: one or two sentences, 2–3 named features, ending on a trust signal ("No cloud. No subscription.") or differentiator.
- Section headings: 1–4 words ending with a period for calm ("How it works." "What you earn."); no "Discover", "Unlock", "Experience", "Explore".
- Body: contractions, dramatic rhythm, concrete examples, one idea per paragraph, bullets only for 3+ parallel items.
- CTAs: 1–3 words, verb + outcome; never "Click here", "Learn more", "Submit". Match what happens next ("Buy" to checkout, "Download Free" to trial, "Start" to signup).

## SEO + Social Baseline

Every page sets:

```html
<title>Page Name — Brand</title>
<meta name="description" content="..." />  <!-- under 160 chars, unique per page -->
<link rel="canonical" href="https://domain.com/path" />

<meta property="og:type" content="website" />  <!-- "article" for blog posts -->
<meta property="og:url" content="..." />
<meta property="og:title" content="..." />
<meta property="og:description" content="..." />
<meta property="og:image" content="https://domain.com/og/page.png" />
<meta property="og:image:width" content="1200" />
<meta property="og:image:height" content="630" />
<meta property="og:image:alt" content="Two calendars side by side with their overlapping appointments highlighted" /> <!-- describe the actual image -->
<meta property="og:site_name" content="Brand" />

<meta name="twitter:card" content="summary_large_image" />
<meta name="twitter:title" content="..." />
<meta name="twitter:description" content="..." />
<meta name="twitter:image" content="..." />
<meta name="twitter:site" content="@handle" />
```

Use the site's existing generator or the PNG from the design handoff. Start with a 1200×630 canvas, not a guarantee of identical crops. Give each page a representative image and an absolute public image URL. In the [Open Graph protocol](https://ogp.me/#structured), `og:image:alt` describes what the image shows, not a caption or a keyword list.

Website preview acceptance:
1. For a changed public title or description, use a fresh DataForSEO lookup within the approved budget for the intended market and language. Compare the wording to the page's purpose; record the query, locale and result separately from image review. No live result means the keyword check is pending, not passed.
2. After deployment, run the bundled `scripts/check_og.py` with Python 3 and the published page URL as its positional argument. Use the absolute script path listed when this skill loads. Check the initial HTML without JavaScript, compare the returned copy to the approved copy, and confirm the fetched image and its dimensions. Read the alt text against the picture: a nonempty string alone cannot establish accuracy.
3. Inspect that same public URL in the target platform's official preview, e.g. [LinkedIn Post Inspector](https://www.linkedin.com/post-inspector/) or [Meta Sharing Debugger](https://developers.facebook.com/tools/debug/). Compare the selected image, crop and visible headline at feed size; refresh a stale preview and record platform, URL, date and outcome. If access or deployment is unavailable, mark platform preview pending. A successful HTTP check is not a platform preview.

JSON-LD for a software product:

```json
{
  "@context": "https://schema.org",
  "@type": "SoftwareApplication",
  "name": "...",
  "description": "...",
  "url": "...",
  "applicationCategory": "UtilitiesApplication",
  "operatingSystem": "macOS 14+",
  "offers": {
    "@type": "Offer",
    "price": 49,
    "priceCurrency": "USD",
    "availability": "https://schema.org/InStock"
  },
  "publisher": { "@type": "Organization", "name": "...", "url": "..." }
}
```

Add `Organization`. `FAQPage` is harmless, but Google stopped showing FAQ rich results on 7 May 2026 (from 2023 they had shown only for authoritative government and health sites); don't promise a rich result from it. The software-app rich result needs a real `aggregateRating` or `review` (otherwise no stars, though other parsers still benefit). Never invent ratings or review counts — it violates Google's structured-data policy and the US FTC fake-review rule.

Canonical and sitemap: `<link rel="canonical">` on every page; static `sitemap.xml` of all routes with accurate `lastmod` (Google ignores `priority` and `changefreq`); `robots.txt` allowing everything except `/api/` and `/_`.

## Error Pages (404, 5xx)

One error component (`+error.svelte`, `error.tsx` or equivalent) branching on `status`: 404 a light on-brand line ("Page not found."), 5xx an honest "Something broke on our end", others the real message in a plain frame.

- Monospace status pill, friendly headline, one human sentence (no stack trace), "Back home" primary CTA + one secondary path, 3–5 common links.
- Same nav, footer, tokens and dark mode; `<title>404 — Brand</title>`; `<meta name="robots" content="noindex">`; no third-party calls, so it renders when APIs are down.
- Static sites emit `404.html` from the same component (SvelteKit: `adapter({ fallback: '404.html' })`); Cloudflare Pages, Netlify, Vercel and S3 serve it for unknown routes.
- Don't: timed auto-redirects, a search box with no backend, stock "lost robot" art, blaming the user ("You typed the wrong URL").

## Animation (Progressive Enhancement)

Keep the hero, offer and final state visible before scripts run. For a below-fold diagram, motion can connect two visible steps without hiding either. This example animates only a decorative connector in response to user intent; the labels and link always work:

```css
.step-link .arrow { display: inline-block; }
@media (prefers-reduced-motion: no-preference) {
  .step-link .arrow { transition: transform 160ms ease-out; }
  .step-link:is(:hover, :focus-visible) .arrow { transform: translateX(.2em); }
}
```

Keep the arrow out of the accessible name with `aria-hidden="true"`. For a state change, update content and focus even if `document.startViewTransition` is absent or motion is reduced. For scroll-linked decoration, feature-detect the timeline used and keep native scrolling; don't hide elements waiting for IntersectionObserver. Verify the CTA with JS off and motion reduction on. For a demo, prefer a poster and user-initiated playback; provide a visible keyboard-operable pause control and the same information in text or stills.

## Responsive Rules

Add a breakpoint where the content stops working: a headline clips, a comparison loses its labels or navigation wraps into the CTA. Check between breakpoints with long real content.

- 3-column grids → 1 column on mobile, max-width 480px centered; 2-column feature blocks stack on tablet, both full-width.
- Components living in different column widths (pricing cards, feature blocks) can use container queries (`@container`, Baseline since 2023).
- Hero `clamp()` handles headline sizing — no manual mobile override.
- Tap targets ≥ 44×44px on mobile; WCAG 2.2 AA's floor is 24×24px with spacing.
- Tables: `overflow-x: auto` wrapper, `min-width` on the table.

## Performance Targets (Core Web Vitals, 2026)

Google judges Core Web Vitals on field data at p75, mobile and desktop separately: LCP ≤ 2.5s, INP ≤ 200ms (replaced FID in 2024), CLS ≤ 0.1. Lab Lighthouse is a smoke test — the verdict is CrUX / Search Console or your RUM.

- LCP: aim ≤ 1.5s — prerendered HTML, system fonts, LCP image with `fetchpriority="high"`, never `loading="lazy"` on it.
- INP: under ~50KB gzipped JS, no hydration of static sections, defer or drop third-party tags (chat widgets, heatmaps, tag managers), break up long tasks.
- CLS: explicit width/height (or `aspect-ratio`) on images and embeds; reserve space for late-injected content.
- Images: AVIF or WebP via `<picture>` with `srcset`/`sizes`, SVG for illustrations, PNG only for pixel-exact screenshots.
- Inline critical above-the-fold CSS if your stack supports it.

## Accessibility (WCAG 2.2 AA)

Use WCAG 2.2 AA as a design target. A spot check does not establish conformance or determine which laws apply.

- Contrast: 4.5:1 body text, 3:1 large text and UI boundaries, in both themes.
- Focus: visible ring on every interactive element, never hidden behind the sticky nav (2.4.11) — set `scroll-padding-top: var(--nav-height)` on `html`.
- Semantics: one `<h1>`, ordered headings, `<header>/<nav>/<main>/<footer>` landmarks, real `<button>` and `<a>`.
- Motion: honour `prefers-reduced-motion`; no auto-moving content over 5s without a pause control.
- Media: captions on video with speech, meaningful `alt`, decorative images `alt=""`.

## Forms (signup, waitlist, checkout)

Every field costs conversions; ask only what the next step needs — usually just email.

- Visible `<label>` per field; placeholder is not a label.
- Correct `type`, `autocomplete` (`email`, `name`, `tel`, `one-time-code`) and `inputmode`, so autofill and the right mobile keyboard work.
- Single column, primary button right under the last field, label repeating the outcome ("Get the download link").
- Validate on blur, not per keystroke; error next to the field, linked via `aria-describedby`; keep the user's input.
- Don't block paste, don't ask for the same data twice (3.3.7), no puzzle CAPTCHAs (3.3.8) — use an invisible bot check or honeypot.
- Say what happens after submit and how often you'll email.

## Anti-Patterns (Don't)

- Autoplay video with sound or a heavy hero video (a muted `playsinline` loop only with poster, small file and pause control); full-bleed background videos dominate LCP and bandwidth
- Price gated behind "Contact us" unless you genuinely sell enterprise
- Newsletter modals that interrupt reading
- Stock photos of laptops/teams/handshakes; "Award winning" or trust-badge soup in the hero; "Trusted by X companies" without real logos and numbers
- CTA buried below 4 sections
- AI-sounding copy
- Scroll-jacking the wheel event; hiding nav on scroll (visitors lose orientation)
- Non-essential tracking before resolving the site's privacy and consent requirements; a cookieless implementation is not a legal determination

## When to Break the Rules

Patterns are calibrated for $20–200 indie/SaaS products for individuals or small teams; add depth and proof as price rises.

- Premium (>$500): case studies, named customers, ROI calculator; one page may not be enough.
- Enterprise B2B: gate pricing behind a demo if the sales motion needs qualification.
- High-emotion products (luxury, lifestyle): typography and imagery outweigh spec lists.
- Developer tools: code samples in hero, GitHub stars badge, technical spec sheet upfront.

## Examples

Hero:
- ❌ "Revolutionary AI-Powered Voice Recognition Software for Modern Professionals"
- ✅ "Talk to your computer, don't type." Subtitle: Voice to text with smart cleanup, live translation, meeting summaries. No cloud. No subscription. Your voice never leaves your Mac.

Pricing:
- ❌ "Get a quote" or "Starting at $—"
- ✅ Vext: $49 once · $0 in year 2 vs cloud voice tools: $10–30 /month · $120–360/year

CTA:
- ❌ "Click here", "Submit", "Get started"
- ✅ "Download Free" (verb + outcome), "Buy for $24.50" (verb + price clarity), "Apply to join" (verb + commitment level)

Comparison row:
- ❌ "Cloud-dependent · Account required"
- ✅ "Audio sent to third-party servers · Requires monthly subscription · Account + login required"

## Pre-Ship Checklist

- [ ] Hero passes the 3-second test: what it is and what to do
- [ ] The next action is identifiable on desktop and mobile without hiding essential terms
- [ ] Dark mode tested — no contrast bugs
- [ ] Reflow at 320 CSS px, long copy, touch and intermediate widths checked
- [ ] Copy uses the approved voice and avoids dead vocabulary.
- [ ] New-tab links use `target="_blank"` (`noopener` is now default; `rel="noreferrer"` only to hide the referrer)
- [ ] Informative images have descriptive `alt`; decorative images use empty `alt`
- [ ] Published URL passes the bundled preview check; actual platform preview checked for crop and stale content, or explicitly marked pending
- [ ] Lab trace recorded; report field LCP, INP and CLS at p75 when available. Automated scores do not establish accessibility or conversion
- [ ] Keyboard-only pass: every control reachable, focus visible and never under the sticky nav; usable at 200% zoom
- [ ] Tested on an actual mobile device (not just DevTools)
- [ ] No console errors in production build
- [ ] Form submissions / CTAs work end-to-end
- [ ] 404 page exists and matches brand
- [ ] Sitemap.xml lists every page
- [ ] Canonical URL set on every page
- [ ] Proof is real, attributable and close to the claim it supports
