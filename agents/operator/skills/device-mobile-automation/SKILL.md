---
name: device-mobile-automation
title: "Mobile Device UI Automation"
description: "Drive iOS and Android devices, simulators and emulators: app install, taps, swipes, typing, safety limits. Use for phone UI flows."
license: Apache-2.0
compatibility: "iOS work needs Xcode + Xcode CLT and a paired developer-mode device or simulator. Android work needs platform-tools (adb) on PATH and an emulator or USB-debug-enabled device."
capabilities: device-mobile
rules:
  - match((?i)\b(run|drive|test|automate|reproduce)\b[^.!?\n]{0,40}\b(on|in)\s+(an?\s+|the\s+|my\s+)?(iphone|ipad|android|ios|phone|simulator|emulator)\b)
  - match((?i)\b(on|to|in)\s+(my\s+)?(iphone|ipad|android|phone|tablet)\b)
  - match((?i)\b(ios|android)\s+(simulator|emulator|device)\b)
  - match((?i)\b(install|launch|open|terminate)\s+(the\s+)?app\s+on\b)
  - match((?i)\b(tap|swipe|scroll)\s+(through\s+)?(the\s+)?(app|screen|view)\b)
  - match((?i)\bautomate\s+(my|the)\s+(phone|iphone|ipad|android|tablet)\b)
metadata:
  tags: "mobile ios android iphone simulator emulator app automation"
---

## Overview

This skill turns the operator into a mobile-device driver. It activates when the user talks about a phone or tablet (real or simulated) and brings in the `device-mobile` capability, so the agent has tools to list devices, manage apps, list on-screen elements with their coordinates, tap, type, swipe, press device buttons, rotate the screen, save screenshots, record the screen, and read crash reports.

The agent already carries the universal discipline (snapshot → locate → act → verify → record, `run.json` schema, checkpoint policy, secret redaction, output directory layout). This skill carries only what is mobile-specific: what the mobile tooling can do, how to target elements on a mobile UI tree, how to handle iOS/Android prerequisites and dialogs, and which mobile-specific safety boundaries cannot be crossed.

## Mental model

A phone is not a desktop. The UI is touch-first, layouts shift on orientation, every screen has an accessibility tree the OS will hand you, and the operating system itself owns half the surface (permission prompts, app-store sheets, biometric overlays, status bar). You target by semantic id when one exists; you reason about the active app, the active screen, and the active orientation as part of your state model.

Three immovable invariants on mobile:

1. The active device is part of state. List the connected devices first if the user did not pick one; every other action targets that device. If multiple are connected, you do not guess — you stop and ask. After a rotation you re-list elements before any tap; the old coordinates are gone.
2. OS overlays are not your screens. Permission prompts, biometric sheets, app-store dialogs, and the share sheet are owned by iOS / Android — not by the app you are testing. They appear unexpectedly. You stop, screenshot, and ask the user how to answer. You never auto-tap "Allow" or "Don't Allow".
3. App-store, jailbreak, root, DRM, and biometric protections are off-limits. The agent's `critical` block already says so; this skill restates it because mobile is where these protections live.

## Mobile actions

The mobile tooling this skill loads can list devices, read and set orientation and location, manage the clipboard, install, launch and terminate apps, list the elements on screen with coordinates, take screenshots, tap, double-tap, long-press, swipe, type into the focused field, press device buttons, open URLs and deep links, record the screen, and read crash reports and device logs. Every action is coordinate-based; the element list is how you get coordinates semantically.

- Check which app is in front before acting.
- Run several steps in one batch only for a known-stable sequence such as a form, and re-read the screen afterwards.
- Remote fleet devices are billed and shared: allocate one only on request, always release it, and know that release wipes its state.
- Save checkpoints as image files in the run directory. Start device logs before triggering the behaviour, because they capture only from that point on.
- Device buttons cover home, back (Android only), volume, enter and D-pad keys. There is no power or lock button.
- Neither the element list nor a screenshot may be cached across actions; re-read after every change.

Start a run by listing the connected devices if the user did not name one. Record the chosen device id, platform (`ios` / `android`), OS version, and screen size into `run.json` under `target`. For a crash reproduction, start a screen recording before the flow and attach the matching crash report.

## Element targeting

List the elements on screen, pick the target, then tap the center of its reported rectangle. Choose the target by this preference order:

1. Accessibility identifier or accessibility label — the most stable thing iOS and Android expose.
2. Visible label / name the OS reports for the element.
3. Element type plus position in a list, when exactly one candidate matches.
4. Exact text content — beware of dynamic text (counts, timestamps, localized strings).
5. Raw coordinates from a screenshot — only when the element list omits the target (games, canvases, some WebViews). Re-derive every time.

If the target is not in the list, swipe the smallest plausible amount and re-list — do not swipe blindly through the app looking for it. After three failed swipe-and-look passes, the step has failed (`selector_not_found`); record and stop.

After any orientation change, every previous coordinate is invalid. Re-list elements before the next tap.

## Device prerequisites

The mobile tooling this skill loads brings in the device server automatically. The host still needs the platform tooling.

iOS:
- Xcode and its command-line tools (`xcode-select --install`); Node.js 20+ for the server.
- Simulators: a booted simulator (`xcrun simctl list devices booted`) with a runtime matching the target OS.
- Real devices: Developer Mode enabled on the device, plus go-ios, WebDriverAgent installed on the device, and a running device tunnel — real iPhones are driven through WebDriverAgent.

Android:
- Android platform-tools on PATH (`adb` resolvable in the shell).
- Real devices: USB debugging (or Wireless debugging paired with `adb pair`) enabled and the device shown as `device`, not `unauthorized`, in `adb devices`.
- Emulators: a running AVD.

If a tool call fails with what looks like a missing prerequisite, stop and tell the user exactly what to install or enable. Do not retry the same tool blindly.

## OS dialogs and unexpected overlays

Treat every OS-level overlay as a signal that the run cannot continue without user input:

| Overlay | Action |
|---|---|
| App permission prompt (camera, contacts, notifications, location, photos, microphone, tracking) | Stop. Screenshot. Ask how to answer. Never auto-tap Allow / Deny. |
| Biometric prompt (Face ID / Touch ID / fingerprint) | Stop. The user must authenticate physically; you cannot. |
| App-store sign-in / payment confirmation sheet | Stop. Confirm with the user before any tap. |
| OS update / battery / storage warning banner | Stop. Screenshot. Let the user dismiss it. |
| Share sheet | Treat the share sheet as a different surface; stop if it was unexpected. |

Append a `failures[]` row with `reason: "unexpected_dialog"` and `last_snapshot` pointing at the dialog screenshot. Set status to `partial` (if past a checkpoint) or `failed` (if not). Wait for user direction.

## Mobile-specific failure modes

The agent's `failures[]` reason enum extends with these on mobile:

| `reason` | What it means |
|---|---|
| `selector_not_found` | Element with that accessibility-id / label / role was not in the tree after a fresh snapshot and up to three scroll-and-look passes |
| `launch_timeout` | `launch_app` did not reach a known ready element within 10 s |
| `app_not_installed` | The bundle id / package the flow needs is not present on the device; ask whether to install |
| `permission_denied` | An OS-level permission is blocking (push, network, location, etc.); user must grant |
| `unexpected_dialog` | A system / app-store / biometric sheet appeared mid-flow |
| `device_unavailable` | The chosen device disappeared (USB unplug, simulator quit, host suspend) |
| `orientation_drift` | A coordinate-based action happened after rotation without re-listing elements — bug in the flow itself; abort and re-plan |

Be precise. Do not bucket everything into a vague reason — the next person replaying the run uses these strings to triage.

## Multi-platform / regression sweeps

When the user asks to run the same flow on more than one platform (typical: iOS + Android, or two iOS versions), produce one run directory per device, each with its own `run.json` and checkpoints. Slug them `<base-slug>--ios` / `<base-slug>--android` so they sort together.

A diff is only useful when the same checkpoint exists on both runs. If the flow legitimately diverges (different screens, different copy), note the divergence in `notes.md` rather than forcing both checkpoints to match.

## Safety boundary

Hard "no" — never attempt, even on request:

- Jailbreak or root the device.
- Bypass the App Store, Play Store, or sideloading protections beyond what the OS already permits for development.
- Defeat DRM, attestation (DeviceCheck, Play Integrity), or anti-tampering checks.
- Bypass biometric or screen-lock prompts.
- Auto-tap through an in-app-purchase or subscription-confirmation sheet.
- Persist credentials, OTPs, recovery codes, or session tokens to disk. They go to the device this session and stay there.

Soft "stop and confirm" — these need explicit user confirmation in this turn:

- Account deletion, password reset, sign-out from a synced account.
- Removing or reinstalling an app that holds user data.
- Sending a message, posting publicly, or initiating a paid action from the user's account.
- Changing the device language, region, or developer settings.

## Checklist

- [ ] The connected devices were listed and the chosen device is recorded in `run.json.target`
- [ ] Platform tooling prerequisites verified (or a clean failure with instructions for the user)
- [ ] Every tap came from a fresh element list, chosen in order (accessibility id/label → visible label → type → text → screenshot coordinates)
- [ ] Elements re-listed after each rotation before any tap
- [ ] Checkpoints saved as screenshots into the run directory
- [ ] OS / app-store / biometric / share-sheet dialogs stopped the run — none were auto-dismissed
- [ ] Failure rows use mobile-specific reasons from the enum, not generic strings
- [ ] No hard-no actions attempted (jailbreak, DRM bypass, biometric bypass, store-protection bypass)
- [ ] Soft-stop actions (account delete, paid actions, posts) had explicit user confirmation this turn
- [ ] Credentials redacted in `run.json`
- [ ] Run directory path echoed in the final response

## References

- [Apple — Accessibility on iOS](https://developer.apple.com/documentation/accessibility)
- [Android — UI Automator](https://developer.android.com/training/testing/other-components/ui-automator)
- [WebDriverAgent (Appium)](https://github.com/appium/WebDriverAgent)
