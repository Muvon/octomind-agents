---
name: design-apple-apps
title: "iOS App Design: iPhone, iPad and Mac"
description: "Review native app flows against Apple Human Interface Guidelines. Check touch targets on iPhone, resizable iPad layouts and keyboard focus on Mac."
license: Apache-2.0
rules:
  - match((?i)\b(?:design|redesign|prototype|review|critique|adapt)\b.{0,45}\b(?:app|flow|screen|layout|interface|navigation|toolbar|ui|ux)\s+(?:for|on|to)\s+(?:the\s+)?(?:iphone|ipad|ios|ipados|mac|macos)\b)
  - match((?i)\b(design|redesign|review|critique|sketch|prototype|audit|adapt)\b.{0,70}\b(ios|ipados|macos|iphone|ipad|mac)\s+(?:native\s+|desktop\s+|mobile\s+)?(?:apps?|interfaces?|navigation|toolbars?|screens?|layouts?|flows?)\b)
  - match((?i)\b(ios|ipados|macos|iphone|ipad|mac)\s+(?:app\s+)?(?:interface|ux|ui|navigation|toolbar|screen|layout|flow)\b.{0,40}\b(design|review|critique|spec|audit|redesign)\b)
  - match((?i)\b(apple.s?\s+human\s+interface\s+guidelines|apple\s+hig|liquid\s+glass)\b.{0,40}\b(review|design|usability|contrast|navigation)\b|\b(review|design|audit|critique)\b.{0,55}\b(apple\s+hig|liquid\s+glass)\b)
---

## Overview

Use for a native Apple app screen, flow or design review. Deliver the shortest path through the user's primary task on each requested platform, including what happens when the task fails. A shared data model is not a reason to ship the same interaction everywhere.

## Mental model

Start with the user's content, input method and available window space, not device mockups. Native conventions make frequent actions predictable; depart from one only for a specific user benefit. Distinguish a proposed design, a screenshot observation and a behavior verified on a device.

## Rules

1. Name one task and success condition (for example, “resume editing the same document after reopening”). Record supported systems and the evidence available. Read the relevant platform HIG section and cite its URL alongside the decision it supports. When the page needs JavaScript, read Apple's DocC JSON for that page (for example, [Designing for iOS](https://developer.apple.com/tutorials/data/design/human-interface-guidelines/designing-for-ios.json)). Distinguish Apple's guidance from your recommendation and from behavior observed in the supplied build. Don't infer a shipping feature from a keynote or a beta screenshot.
2. Map entry, primary action, feedback, interruption and recovery. Show the first-use/empty, loading, populated, denied/offline, and destructive/undo states that change that path. Ask for permission at the action that needs it; show how to continue without it.
3. Specify what adapts:

| Surface | Design decision | Acceptance check |
|---|---|---|
| iPhone | Give frequent destinations stable navigation and detail its own back path. Prefer a system sheet for a bounded task, not a stack of modal screens. | At accessibility text sizes and with the keyboard open, the primary action is reachable, labels wrap and dismissal does not silently discard work. |
| iPad | Define when sidebar, content and detail collapse. Keep selection when the window resizes; support touch as well as pointer and hardware keyboard. | Resize during the task, then complete it without a pointer. No essential action depends on hover or a hidden gesture. |
| Mac | Use the menu bar for discoverable commands, the toolbar for frequent actions, and context menus for shortcuts. Define the focused window, selection and undo target. | Open two documents, change focus, invoke the shortcut and undo. Only the intended document changes. |

4. Use system materials and controls first. Liquid Glass belongs to navigation and controls above content, not behind every paragraph. Review light/dark appearance over busy content, Increase Contrast, Reduce Transparency and Reduce Motion. Provide a labeled button or menu equivalent for gesture-only actions.
5. Specify VoiceOver names, reading and focus order, keyboard traversal, actionable error announcements, long localized strings and right-to-left layout where applicable. Turn a screenshot concern into a test: it cannot establish spoken order, motion comfort or input latency.

## Example

A swipe-only delete in a phone list doesn't become a Mac interaction by making the row wider. Keep the swipe shortcut on iPhone, add a discoverable Delete action, and route the Mac menu command to the focused selection. Verify that Undo restores the same item.

## Checklist

Deliver a flow or annotated screens, the platform differences, and a short list of acceptance tests. For each blocker name the affected task, evidence, smallest fix and how to retest. For implementation, hand back platform, task, selected interaction, evidence and a pass/fail scenario (starting state, action, expected result). If the source or artifact is unavailable, say which recommendation is not grounded; label device checks not run separately.

## References

- Apple's [iOS](https://developer.apple.com/design/human-interface-guidelines/designing-for-ios), [iPadOS](https://developer.apple.com/design/human-interface-guidelines/designing-for-ipados) and [macOS](https://developer.apple.com/design/human-interface-guidelines/designing-for-macos) Human Interface Guidelines.
- [Adopting Liquid Glass](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass).
