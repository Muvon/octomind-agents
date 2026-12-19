---
name: video-script-writing
title: "Video Script Writing: Hooks, Beats and CTAs"
description: "Write short- and long-form video scripts with hook options, timestamped beats, voiceover, on-screen text, b-roll cues and a CTA when the brief needs one."
license: Apache-2.0
compatibility: "Stack-agnostic; web search for stats and competitor ads is optional."
capabilities: websearch variety
rules:
  - match((?i)\b(write|draft|rewrite|punch up|tighten)\b.{0,40}\b(video|reel|tiktok|shorts?|youtube|ad|ugc|explainer|promo)\s+scripts?\b)
  - match((?im)(?:^|[.!?:;]\s+|\b(?:please|then|and|can you|could you|to|should|need to|needs to|want to|ready to|go ahead and|before we|after we)\s+)(write|draft|rewrite|give me|need|want|turn)\b.{0,30}\b(a|the|my|an)\s+(\d+[- ]second\s+)?scripts?\s+(for|of)\b)
  - match((?im)(?:^|[.!?:;]\s+|\b(?:please|then|and|can you|could you|to|should|need to|needs to|want to|ready to|go ahead and|before we|after we)\s+)script\s+(a|an|the|my)\s+\d+[- ](second|sec|minute|min)\b)
  - match((?i)\b(write|draft|give me)\b.{0,30}\b(voice-?over|vo)\s+(lines?|copy|script)\b|\b(draft|write)\s+timestamped\s+(voice-?over|vo|script)\b)
  - match((?im)(?:^|[.!?:;]\s+|\b(?:please|then|and|can you|could you|to|should|need to|needs to|want to|ready to|go ahead and|before we|after we)\s+)(write|draft|give me|need|want)\b.{0,20}\b(some|ten|five|three|a few|\d+)?\s*(punchy\s+)?hook\s+(variants?|options?|lines?)\b)
  - match((?im)\b(i|we)\s+need\s+(a|the)\s+(\w+\s+)?scripts?\s+for\b|(?:^|[.!?:;]\s+|\b(?:please|then|and|can you|could you|to|should|need to|needs to|want to|ready to|go ahead and|before we|after we)\s+)(write|draft|give me)\b.{0,30}\bscripts?\s+for\b)
  - match((?i)\b(beat-by-beat|timestamped|chaptered)\s+scripts?\b)
  - match((?i)\b\d+[- ]second\s+(instagram\s+)?(reels?|shorts|tiktok|youtube)\s+scripts?\b)
  - match((?i)\b(adapt|turn|convert)\b.{0,60}\binto\s+a\s+\d+[- ]second\s+(video\s+)?scripts?\b)
  - semantic(write the script for a 30 second ad with three hook options, 0.77)
  - semantic(draft a timestamped script with on-screen text and b-roll cues for my reel, 0.74)
  - semantic(write a voiceover script with one call to action for a youtube video, 0.72)
---

## Overview

Write for one viewer and one outcome. In a practical short, start from a real question or decision, show an original demonstration or observation under the conditions that matter, and leave the viewer able to do, decide or understand something. A story, joke or performance can instead deliver a revelation, laugh or emotional turn. The deliverable is a text artifact: script, beat sheet, on-screen text, voiceover and visual cues. It does not generate media, plan shots or publish.

## Mental model

The hook makes a promise, the body earns it, and the ending delivers it. Write what the picture proves and what the words explain. If the asset or evidence doesn't exist yet, specify what to capture and mark the outcome unverified; don't write the expected result as a fact.

## Rules

### Workflow

1. Establish the viewer, their need, the platform and placement, goal, available evidence, and whether narration or a CTA serves the brief. Choose the shortest duration that still lets people follow the action and read the text; check the current placement limits. Ask once for missing essentials; don't repeat the brief. Recall relevant brand voice, banned phrases, past scripts and approved claims.
2. Use real viewer questions, supplied footage or records, or primary sources to ground the angle. For how-tos, show the starting point, action and observable result. For comparisons, keep test conditions comparable or explain what differed. For reviews, say who it's for, the observed upside and a meaningful tradeoff or untested case. Attribute experience to the person who actually had it; never invent a test, quote or testimonial. Cite verified stats inline as `(Source: name, year)`. Cut unsupported details or mark them `TBD — verify before publish`; never voice them as facts. For a request about current creative, sample the relevant library (e.g. TikTok Creative Center or Meta Ads Library) for examples, not proof of what performs.
3. Open on the result, problem or story tension. Draft the hook and final line before the body; identify the share trigger up front if sharing is a goal. Draft three distinct hooks by default for standalone scripts unless the brief specifies otherwise; the short-video workflow calls for five variants of the first two seconds, each with its line and what is on screen. For standalone scripts, recommend a hook the body can deliver. Use timestamps per beat and cut greetings, repeated claims and padding. In long-form, vary the pace with the material; at chapter turns or likely drop points, use a new question, reveal or example to renew attention, not a reset or filler. For a share trigger, say who would send it to whom and why. Don't impose fixed organic hook, length, pacing or retention thresholds.
4. Use overlays to label the action or result. For social shorts, plan synchronized captions for speech and meaningful sounds by default unless the brief explicitly opts out; for other formats, add captions or subtitles when the brief asks. An editorial overlay substitutes only when it covers the corresponding audio completely and is synchronized to it. For narrated clips, describe essential visual details in the narration where possible. For silent or muted viewing, make the essential sequence, conditions and result understandable without audio; provide a text alternative for essential visual information when needed. Preview at phone size and leave time to read and process.
5. Deliver the payoff in the video, not behind a follow, comment or link. End on the result, necessary caveat or earned story beat. A visual or verbal loop is optional; keep it only if the ending still lands. For an ad, match the offer to the brief and give one specific CTA after the value is clear; check claims and required disclosures. For organic video, add a next step only when it helps. If packaging copy is requested, adapt it to the destination and match its promise and limitations to what the cut actually delivers.
6. Use the approved brand voice. Replace stock phrasing, repetitive cadence and vague superlatives ("fast", "the best") with concrete, supported detail. Use the 4 Us (useful, unique, ultra-specific, urgent) as a copy pass, not a reason to invent urgency or a claim.

### Timing and read-through

- For a standalone short, try a 1.5–3s opening if the viewer can read the overlay, hear the line and register the image in that time. This is a flexible drafting example, not a platform rule; the workflow's two-second hook window is separate.
- Count only spoken words, including spoken disclosures. Expand numbers, units and symbols as they will be said (e.g. `2.5 cm` → “two point five centimeters,” four words). Budget per beat as well as for the whole cut. Net voiced seconds = allotted time minus planned pauses, silent action and other time reserved without VO. As English house estimates, try ~2.5 words/sec (wps) for a comfortable read or ~3.5 wps for an energetic one, not standards. In a 30s cut with 6s reserved without speech, 24s × 2.5 ≈ 60 words or 24s × 3.5 ≈ 84 words; these are rough budgets, not targets.
- Time a real read aloud with the intended speaker and delivery, including pauses, emphasis, names and numbers. If a line overruns its beat or buries a visual, cut repeated or nonessential words, move the line or retime the shot; keep enough time for the payoff and any necessary condition, caveat or disclosure. Then read again. Check the overlay separately at phone size. Don't speed up the read to rescue a crowded draft.
- At handoff, report the two checks separately: for a timed read, give the speaker or delivery used and measured time against the slot for each tight beat; for a phone-size preview, name what you previewed and the readability result. If a check wasn't done, mark it `pending` and say what needs checking; a word-count estimate or text-only card list is not evidence. Even when the total fits, flag each tight beat by timestamp with spoken word count, net VO time, and the needed adjustment or next check.
- Use `no narration` when there is no VO; music, effects or supplied speech may still be present. Use `silent` only when there is no audio. Mark the narration read `not applicable` when there is no VO, but still report the phone-size preview status.

### Ads and disclosures

- For an ad, identify what the audience already knows (unaware, problem-aware, solution-aware, product-aware or ready to act). If a framework helps, pick one per script and explain why: HSO (hook, story, offer) to introduce an offer to a cold audience; PAS (problem, agitate, solution) for a known problem; BAB (before, after, bridge) for a demonstrable change; FAB (feature, advantage, benefit) to explain a product; AIDA (attention, interest, desire, action) to lead interested viewers to the next step. These are drafting options, not platform rules or organic defaults.
- A final 3–5s CTA is one ad drafting option, not a mandatory slot. Leave enough time to say, read and understand the action; avoid engagement bait.
- Paid creators, sponsorships, gifts and other material connections trigger a disclosure check. Check AI avatars, cloned voices, realistic AI-generated scenes and meaningfully altered media separately. Verify the intended platform, placement and jurisdiction; record wording, on-screen or spoken placement, and platform settings. For US endorsements requiring disclosure, include it in the video with the endorsement, not just in the post copy. Under 16 CFR § 255.0(f), disclose in the same modes as the representation: on screen if visual, aloud if audible, and both if the representation uses both. Never invent first-person results for an actor or AI avatar. Use neutral presenter framing or an authorized, documented testimonial without implying unsupported typical results.

### Original contribution

For reused media, separately verify permission and name what your demonstration, explanation or story adds. A crop, speed change, watermark or narration of the obvious is not a substantive contribution. [Meta's March 2026 originality update](https://about.fb.com/news/2026/03/rewarding-original-creators-on-facebook/) gives examples for Facebook Feed and Reels, not a rule for other platforms or a grant of reuse rights.

## Examples

Illustrative review, not a test result: “Will this bag fit a rigid lunchbox and a water bottle?” Show a real packing take with the lunchbox dimensions and the bottle in its usual pocket. If the zip closes only with the bottle moved inside, show both arrangements. End with “Check your lunchbox against the opening; if you need the outside pocket free, check the fit with the bottle in place.” Say who the bag suits under that condition and don't claim durability from a packing test. Use the same limitation in the caption.

## Output format

Save to `./video-out/<slug>/script.md` unless the brief or workflow gives its own format:

```markdown
# Script — <subject>, <platform>, <length>

**Viewer and need:** <who and why they would watch>
**Payoff and last line:** <decision, action, insight or story outcome; exact ending line or silent end frame>
**Evidence and conditions:** <supplied assets, sources, limits or what to capture>
**Aspect and length:** <format and duration>
**CTA:** <one useful next step, or none>
**Ad awareness and framework, if applicable:** <stage, approach and why>
**Share rationale, if relevant:** <who sends it to whom and why>
**Disclosures:** <wording, timing/placement and platform settings; none or pending verification>

## Hook variants
Use this layout for each variant. Example budgets are ceilings to test, not targets:

### A — Fit question · 0–1.5s
- Frame 1: tight overhead on the lunchbox at the bag opening.
- Motion / device: short push-in; stop as the box meets the rim (show the obstacle).
- On-screen text: `Will it fit?` (3 words; try 4 or fewer at 1.5s).
- Voiceover: “Will it fit?” (3 words; ~3 comfortable or ~5 energetic at 1.5s before pauses).

### B — Result first · 0–2s
- Frame 1: close-up of the zip and the bottle in its actual tested position.
- Motion / device: static camera; hard cut from the zip outcome to the setup, only after capturing that outcome.
- On-screen text: `Check the bottle position` (4 words; try 5 or fewer at 2s).
- Voiceover: “The bottle changes the test.” (5 words; ~5 comfortable at 2s before pauses, and only if demonstrated).

### C — Measurement first · 0–3s
- Frame 1: macro on the tape across the mouth of the bag.
- Motion / device: rack focus from the bag rim to the scale (reveal the measurement).
- On-screen text: `Measure the opening` (3 words; try 6 or fewer at 3s).
- Voiceover: “Measure the opening, not the bag.” (6 words; ~7 comfortable at 3s before pauses).

On a longer hold, even a draft cap of ~12 overlay words or ~8 spoken words needs its own read check. Retime the next beat if the selected hook changes length.

**Provisional hook used in this draft:** A, because it asks the exact question the footage answers. **Runner-up:** C, because the measurement gives viewers a concrete starting point. Neither is user-approved.

## Script (timestamped)
| t | Beat | Voiceover if any | On-screen text | Visual / b-roll cue |
|---|---|---|---|---|
| 0–1.5s | Hook | “Will it fit?” | Will it fit? | Overhead close-up; push toward lunchbox at bag opening. |
| 1.5–4s | Test condition | “Measure the opening, not outside.” | Opening, not exterior | Static macro; hold on tape across the inner rim. |
| 4–8s | Demonstration | “Try it with the bottle in.” | Bottle in side pocket | Medium overhead; hold while the box goes in and the zip is tried. |
| 8–12s | Payoff | “If it catches, try the bottle inside.” | Try bottle inside if it catches | Side close-up; match cut between the two actual zip attempts; hold the observed result. |
| 12–16s | Optional ad CTA only | “Check the size guide.” | Size guide | Static screen insert; hold the approved destination and CTA. |

**Total VO word count:** 21 for the 12s cut, 25 with the optional 4s CTA (only if the guide exists). These are illustrative lines; confirm the footage, conditions and payoff before locking the cut.

**Timing handoff:** Timed read — pending (intended speaker, including pauses and emphasis). Phone-size preview — pending (check each card in place against the action, captions and placement UI).
- 0–1.5s hook: 3 spoken words in at most 1.5s before any pause. Check the line, text and first-frame action together; simplify the opening if crowded.
- 1.5–4s test condition: 5 spoken words in at most 2.5s before the pause. If tight, try “Measure the inner opening.” Keep the result hold and the bottle-position payoff.

## On-screen text card list
1. `Will it fit?` — 0–1.5s, upper third.
2. `Opening, not exterior` — 1.5–4s, upper third, clear of the tape.
3. `Bottle in side pocket` — 4–8s, upper third, clear of the pocket.
4. `Try bottle inside if it catches` — 8–12s, upper third, away from the zip.
5. `Size guide` — 12–16s, center (ad only). Check all cards against captions and placement UI.

## Production notes
- Captions: <word-by-word reveal, full-card or per-beat; synchronize and check readability>. Note essential visuals to describe.
- Audio bed: e.g. light instrumental at 85–95 BPM, duck under VO; drop the bed if it masks the zip or narration.
- SFX: e.g. no added whoosh on the 1.5s cut if it masks speech; keep the real zip sound at the payoff and caption it if meaningful.
- Cut pace examples: fast every 1–1.5s, medium 2–3s, slow >3s. Here, use a fast opening cut and longer test/result holds. Name the shot type, motion, subject and capture/source; cut on a change the viewer needs to see, not to meet a pace target.
- Open checks: <source, clearance or claim still to verify>
```

For standalone text-only scripts, deliver the complete script even if the hook is undecided: use the recommended hook provisionally, name the runner-up and leave the final choice of one or two hooks to the user. Do not label a provisional hook user-approved; record the user's selection when they make it. If A/B is requested, hold the rest of the cut and test conditions steady while changing one hook or CTA; if more changes (e.g. recut HSO as PAS), label it a concept comparison. At handoff, surface the timestamps and VO count; useful revision options include tightening, swapping the CTA or adapting to a square cut-down.

## Checklist

- [ ] The opener sets up a payoff the ending delivers without requiring engagement.
- [ ] The evidence is visible or explained, with its relevant conditions and tradeoff; nothing is invented.
- [ ] The script fits the brief's hook count and has timestamped beats without padding.
- [ ] Essential information survives muted viewing; captions and visual description are planned as needed.
- [ ] Total VO words counted as spoken; each tight beat has its own budget and next check or adjustment. Timed read and phone-size preview each have evidence or an explicit pending status (read not applicable without narration). Trims preserve the payoff. Card, audio, cut and b-roll cues are ready for handoff.
- [ ] Any ad framework fits the awareness stage; the ad asks for one specific action after delivering value.
- [ ] Claims, reuse permissions, disclosures and any optional next step are verified or flagged.
- [ ] Script saved at the agreed output path; if the standalone hook is provisional, the runner-up is noted and no approval is implied.

## References

- [Voices: Words-to-Time Conversion](https://www.voices.com/tools/words_to_time_conversion) — estimate from the speaker's measured reading speed; time the intended read rather than treating the house rates as standards.
- [W3C WAI: Audio Content and Video Content](https://www.w3.org/WAI/media/av/av-content/) — plan integrated visual description and time to process at scripting and recording.
- [YouTube: Five tips to master Shorts](https://blog.youtube/creator-and-artist-stories/five-tips-to-master-shorts/) — creator advice on drawing on your own story and experience, not platform policy or a performance guarantee.
- US FTC: [16 CFR § 255.0(f): clear and conspicuous disclosures](https://www.govinfo.gov/content/pkg/CFR-2026-title16-vol1/xhtml/CFR-2026-title16-vol1-sec255-0.html) and [fake reviews and testimonials rule](https://www.ftc.gov/news-events/news/press-releases/2024/08/federal-trade-commission-announces-final-rule-banning-fake-reviews-testimonials); [YouTube's GenAI disclosure examples](https://support.google.com/youtube/answer/14328491?hl=en) apply to YouTube.
