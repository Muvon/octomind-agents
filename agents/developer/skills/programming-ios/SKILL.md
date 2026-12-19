---
name: programming-ios
title: "iOS App Development: SwiftUI and UIKit"
description: "iOS app development with SwiftUI and UIKit: state and data flow, list identity, scenes and resizing, storage, purchases, performance and tests."
license: Apache-2.0
compatibility: "Requires Xcode and the project's supported iOS SDK/deployment target; newer frameworks require availability checks."
capabilities: programming-swift
rules:
  - match((?i)(?:\b(?:build|implement|develop|debug|fix|test|profile|refactor|port|ship|create|make|update|write|optimi[sz]e|adapt)\b.{0,65}\b|\breview\s+(?:(?:(?:a|an|the)\s+)?(?:code|implementation)\s+(?:in|of|for)\s+)?(?:(?:a|an|the|our|existing|native|mobile|desktop|swiftui)\s+){0,3}(?:(?:ios|ipados|iphone|ipad|macos|mac\s+os|osx|mac)\s+(?:(?:native|mobile|desktop|swiftui)\s+)?(?:app(?:lication)?s?|screens?|widgets?|views?|windows?)\s+(?:and|or)\s+(?:(?:a|an|the|our|existing|native|mobile|desktop|swiftui)\s+){0,3})?)(?:ios|ipados|iphone|ipad)(?:(?:\s*,\s*(?:(?:and|or)\s+)?|\s+(?:and|or)\s+|\s*[/+&]\s*)(?:ios|ipados|iphone|ipad|macos|mac\s+os|osx|mac)){0,2}\s+(?:(?:native|mobile|swiftui)\s+)?(?:app(?:lication)?s?|screens?|widgets?|views?|simulator|windows?)\b)
  - match((?i)(?:\b(?:build|implement|develop|debug|fix|test|profile|refactor|port|ship|create|make|update|write|optimi[sz]e|adapt)\b.{0,45}\b|\breview\s+(?:(?:(?:a|an|the)\s+)?(?:code|implementation)\s+(?:in|of|for)\s+)?(?:(?:a|an|the|our|existing|native|mobile|desktop|swiftui)\s+){0,3})(?:apps?|screens?|views?|widgets?)\s+(?:for|to|on)\s+(?:the\s+)?(?:(?:ios|ipados|iphone|ipad|macos|mac\s+os|osx|mac)(?:\s*,\s*(?:(?:and|or)\s+)?|\s+(?:and|or)\s+|\s*[/+&]\s*)){0,2}(?:ios|ipados|iphone|ipad)\b)
  - match((?i)\buikit\b.{0,45}\b(?:views?|controllers?|layout|integration|bug|tests?|crash|focus|window|refactor)\b|\b(?:implement|debug|fix|migrate|bridge|refactor)\b.{0,50}\buikit\b)
  - match((?i)\b(?:ios|ipados|iphone|ipad)\s+(?:app\s+)?(?:development|implementation|lifecycle|deployment|sdk|crash|migration|performance|restoration)\b)
---

## Overview

Use for iPhone and iPad work: SwiftUI, UIKit, life cycle, data, privacy, performance, tests and distribution. Keep the project's UI framework, persistence layer and architecture; fix state ownership, life-cycle behavior and platform integration inside them.

## Mental model

A scene owns its windows, navigation and restoration, not the app delegate. Process launch, scene connection, foreground entry and layout changes are separate events. Keep linked SDK, deployment target and running OS separate: a new SDK can change behavior without a code change and a successful build proves no runtime journey.

## Platform and linked-SDK upgrade

As of December 14, 2026: Apple lists Xcode 27.3 (27C47) and iOS/iPadOS 27.3 as stable. Read the Xcode support matrix and current App Store upload requirements before a release. Inspect `xcodebuild -version`, the selected SDK, `IPHONEOS_DEPLOYMENT_TARGET`, target Info.plist, scene setup, signing and entitlements. Do not change these except as requested.

- Check symbol availability against the deployment target. Use `#available` for a runtime gate; it cannot make an unknown symbol compile with an older SDK. Keep proven legacy paths for supported releases and both compiler/destination variants where applicable.
- iOS 15: `.task(id:)` and StoreKit 2. iOS 16: NavigationStack. iOS 17: Observation, SwiftData, containerRelativeFrame and UIKit trait registration. iOS 18: Tab. iOS 26: Liquid Glass, safeAreaBar and BGContinuedProcessingTask.
- iOS 27.1: check `ArrangementView` and fold-specific APIs against each target. On Xcode 27.1/27.2, APIs specific to iOS 27.1 can fail to compile for Mac Catalyst (Apple issue 185924957). Guard affected references with `#if !targetEnvironment(macCatalyst)` and keep the supported Catalyst path. A runtime `#available` check alone does not fix the compile error.
- On iOS/iPadOS 27, UIKit apps built with the 27 SDK must use the scene lifecycle or they fail to launch. Move window setup, URL delivery and restoration to scene configuration/delegates (or the existing SwiftUI scene), keep process-wide services in app startup, and check the archived plist’s scene manifest for UIKit. Supporting multiple windows is not a prerequisite for adopting scenes.
- The 27 SDK requires a launch-screen key in the built Info.plist (`UILaunchStoryboardName`, `UILaunchStoryboards`, `UILaunchScreen` or `UILaunchScreens`). Test fresh and upgraded installs; compare the old and newly linked builds on the same current runtime where possible to isolate SDK behavior. Review release notes for toolbar/appearance changes, continuous resizing and tab selection: the selection must refer to a visible tab after updates.
- SwiftUI documents `NavigationView`, `foregroundColor`, `cornerRadius` and `tabItem` as deprecated starting in iOS 27.3. Migrate on an authorized upgrade, using supported replacements and checking the minimum OS; deprecation is not removal.

## State and data flow

- Keep editable UI state at its owning scene or view, not in a singleton. Use private `@State` for transient values and owned Observation models, `@StateObject` for owned ObservableObject models and `@Bindable` only where a child needs a binding. Do not initialize a state field both at the declaration and in init; view construction is not a lifecycle event.
- Use stable record IDs and narrow row inputs, never list indices for reorderable rows. Sort/filter outside body when expensive; preserve identity through layout and modifier changes. Never put decoding, I/O or heavyweight initialization in a view initializer.
- Use typed routes or stable IDs for navigation; resolve current data and validate restored state. For search and other view-owned tasks, use `.task(id:)` and gate success and error commits on current input and cancellation; add a request generation if equal query values can identify different requests.

## UIKit, scenes and resizing

- Do not read `UIScreen.main`, `UIApplication.shared` or interface orientation for layout. Take scale and size from the nearest view's `traitCollection` or window scene; pass that context into helpers that lack it.
- Choose layouts from size classes, testing `== .regular`, not from device idiom or orientation: iPhone Duo is a phone with a compact-width outer display and a regular-width inner one. Keep selection and navigation state above any layout branch, so a resize does not reset it.
- `ArrangementView` pairs two views for flat and folded displays. Do not nest it in a scroll view, `NavigationSplitView` or grid, or put a `NavigationSplitView` or `TabView` inside it.
- Use system bars, `TabView` and toolbar items with a title and an icon; custom bars do not move to the iPhone Duo vertical bar. Pin them with `safeAreaInset` or `safeAreaBar`, not fixed padding.
- With Liquid Glass, remove custom backgrounds from bars and split views, and apply glass only to the most important custom controls. Test with Reduce Transparency and Reduce Motion.
- Size hit targets at 44x44 pt (HIG default; the minimum is 28x28 pt).

## Deep links and restoration

- Prefer Universal Links to custom schemes for owned web URLs. Add `applinks:` entries and serve an `apple-app-site-association` file over HTTPS without redirects under `/.well-known/` for each declared host. Match the signed app identifier and intended paths; test an installed build and its web fallback. Custom schemes are not proof of origin.
- In UIKit, normalize cold scene connection options and warm `scene(_:continue:)` / `scene(_:openURLContexts:)` into one route parser; in SwiftUI attach `.onOpenURL` to the scene’s root view (inside `WindowGroup`), not to the `Scene`. Apply to the receiving scene when ready. Deduplicate redelivery where the intent mutates data; do not execute a mutation merely because a URL requested one.
- Parse exact scheme, host and path, validate parameters and resolve identifiers against live data. Authenticate/authorize independently of parsing, including after a sign-in handoff. Keep pending routes per scene; discard malformed, expired or inaccessible destinations visibly where appropriate rather than crashing or revealing private data.

## Background work, storage and purchases

- Persist app state before suspension; the system may terminate without an exit callback. Use background URLSession for transfers that must continue through suspension and reconnect by stable identifier on relaunch. Use BGAppRefreshTask/BGProcessingTask for opportunistic work, not a promised schedule. Register identifiers during launch and handle expiration, cancellation and task completion exactly once. For foreground actions needing continuation on iOS 26+, consider BGContinuedProcessingTask and report progress; handle denied/immediate and deferred scheduling outcomes per policy.
- Give retryable operations stable IDs and checkpoint durable progress before acknowledging completion. Exercise duplicate delivery, expiration, network loss and relaunch. Test locked-device behavior on hardware: protected files or Keychain items may be temporarily unavailable; distinguish that from missing data and never recreate a database on this basis.
- Keep existing Core Data/SwiftData store locations, migration policy and data-protection class. Upgrade copies of populated stores from each supported release; verify record IDs, relationships and pending work after relaunch. With SwiftData, keep the UI context on main and use an owned model actor/context for isolated writes; pass saved IDs rather than live models. Surface migration/save failures; never reset persistent data to recover.
- StoreKit: listen to `Transaction.updates` from launch, reconcile current entitlements, and process verified transactions idempotently. Handle pending, cancellation and revocation distinctly; finish only after delivery. Test interrupted purchases and restore in the appropriate StoreKit environment.
- App Intents and widgets may run without an app scene; reopen durable state and re-check authorization. For user accounts, verify in-app deletion requirements. Inspect privacy manifests and required-reason APIs (including SDKs), and request permissions at the point of use.

## Defaults of generated code to undo

Reviewers report these patterns in generated SwiftUI. In new code write the replacement when the target allows; in a fix or feature, keep the older API the edited code uses and offer the migration separately.

- Use `foregroundStyle`, `clipShape(.rect(cornerRadius:))`, `Tab` and `NavigationStack` with `navigationDestination(for:)` instead of `foregroundColor`, `cornerRadius`, `tabItem`, `NavigationView` and `NavigationLink(destination:)` in lists.
- Use `Button` instead of `onTapGesture` unless the tap location or count matters; give icon buttons text for VoiceOver: `Button("Add", systemImage: "plus", action: add)`.
- Use Dynamic Type text styles instead of `.font(.system(size:))`, and `containerRelativeFrame` or `visualEffect` instead of `GeometryReader` with fixed frames.
- Use `Text(value, format:)` instead of `String(format:)`; `Task.sleep(for:)` instead of `Task.sleep(nanoseconds:)`; do not patch an isolation error with `DispatchQueue.main.async`.
- Filter text the person typed with `localizedStandardContains`, not `contains`, a lowercased comparison or `localizedCaseInsensitiveContains`.
- Generated code invents APIs: confirm unfamiliar symbols on their documentation page.

## Performance, tests and archive

- Use a Release build on hardware with representative data. Record launch, hangs or scroll hitches before/after; use SwiftUI Instruments for body updates, Time Profiler and Swift Executors for the blocking work, and MetricKit for field signals where supported. Simulator timing is not a device baseline.
- Run the declared scheme and test plan on listed destinations (`xcodebuild -list`, `-showdestinations`). Use model/route tests for invalid links and stale writes; keep XCUI tests in XCTest. Exercise cold/warm links, an upgrade over seeded data and resize/rotation mid-edit, with minimum/current runtimes plus real hardware for protected data, background transfers and purchases. On supported 27 runtimes use XCUIVoiceOverService for focus/spoken output and verify manually with VoiceOver, larger type and reduced effects.
- Archive with the project’s Release scheme on `generic/platform=iOS`; check the archive’s merged Info.plist and signed entitlements (`codesign -d --entitlements :-`), embedded extensions/frameworks, privacy manifests and provisioning. Compare executable/dSYM UUIDs with `xcrun dwarfdump --uuid`. Validate/export through the existing distribution path when authorized; test the actual signed artifact and keep its symbols. No upload or release is implied by a successful archive.

## Example

Parse an owned Universal Link into data; routing, authentication and lookup happen after parsing:

```swift
import Foundation

enum Route: Equatable {
    case note(UUID)

    init?(url: URL) {
        guard let parts = URLComponents(url: url, resolvingAgainstBaseURL: false),
              parts.scheme?.lowercased() == "https",
              parts.host?.lowercased() == "notes.example.com",
              parts.port == nil, parts.user == nil, parts.password == nil,
              parts.query == nil, parts.fragment == nil else { return nil }
        let path = parts.percentEncodedPath.split(separator: "/", omittingEmptySubsequences: false)
        guard path.count == 3, path[0].isEmpty, path[1] == "notes",
              let id = UUID(uuidString: String(path[2])) else { return nil }
        self = .note(id)
    }
}
```

## Checklist

- [ ] SDK/runtime/target gates are distinct; scene and launch-screen checks apply to the built product.
- [ ] Links work cold, warm and after sign-in; wrong host, malformed IDs and unauthorized items cannot reach a destination.
- [ ] Resize, cancellation, lock and background expiration preserve state; seeded data upgrades and reopens.
- [ ] Results name the scheme, configuration, destinations and archive checks run, and any device-only checks not run.

## References

- [Apple release feed](https://developer.apple.com/news/releases/rss/releases.rss), [Xcode support matrix](https://developer.apple.com/support/xcode/), [upload requirements](https://developer.apple.com/news/upcoming-requirements/)
- iOS release notes: [27](https://developer.apple.com/documentation/ios-ipados-release-notes/ios-ipados-27-release-notes), [27.3](https://developer.apple.com/documentation/ios-ipados-release-notes/ios-ipados-27_3-release-notes), [26](https://developer.apple.com/documentation/ios-ipados-release-notes/ios-ipados-26-release-notes)
- Xcode release notes: [27](https://developer.apple.com/documentation/xcode-release-notes/xcode-27-release-notes), [27.1](https://developer.apple.com/documentation/xcode-release-notes/xcode-27_1-release-notes), [27.2](https://developer.apple.com/documentation/xcode-release-notes/xcode-27_2-release-notes), [27.3](https://developer.apple.com/documentation/xcode-release-notes/xcode-27_3-release-notes)
- [SwiftUI updates](https://developer.apple.com/documentation/updates/swiftui), [State macro](https://developer.apple.com/documentation/swiftui/state()), [ArrangementView](https://developer.apple.com/documentation/swiftui/arrangementview)
- [Scene-based life cycle](https://developer.apple.com/documentation/uikit/transitioning-to-the-uikit-scene-based-life-cycle), [WWDC26 UIKit adaptation](https://developer.apple.com/videos/play/wwdc2026/278/), [associated domains](https://developer.apple.com/documentation/xcode/supporting-associated-domains), [background transfers](https://developer.apple.com/documentation/foundation/downloading-files-in-the-background), [WWDC26 Instruments](https://developer.apple.com/videos/play/wwdc2026/268/), [Adopting Liquid Glass](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass), [Designing for iPhone Duo](https://developer.apple.com/design/human-interface-guidelines/designing-for-iphone-duo)
- Performance: [SwiftUI](https://developer.apple.com/documentation/xcode/understanding-and-improving-swiftui-performance), [hangs](https://developer.apple.com/documentation/xcode/understanding-hangs-in-your-app), [hitches](https://developer.apple.com/documentation/xcode/understanding-hitches-in-your-app), [launch](https://developer.apple.com/documentation/xcode/reducing-your-app-s-launch-time)
- SwiftData: [CloudKit](https://developer.apple.com/documentation/swiftdata/syncing-model-data-across-a-persons-devices), [ModelContext](https://developer.apple.com/documentation/swiftdata/modelcontext), [ModelActor](https://www.massicotte.org/model-actor/), [objects between contexts](https://www.hackingwithswift.com/quick-start/swiftdata/how-to-transfer-an-object-between-a-background-context-and-the-main-context)
- [Transaction.updates](https://developer.apple.com/documentation/storekit/transaction/updates), [PurchaseResult](https://developer.apple.com/documentation/storekit/product/purchaseresult), [long-running tasks](https://developer.apple.com/documentation/backgroundtasks/performing-long-running-tasks-on-ios-and-ipados)
- [Required reason API](https://developer.apple.com/documentation/bundleresources/describing-use-of-required-reason-api), [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/), HIG [accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility), [privacy](https://developer.apple.com/design/human-interface-guidelines/privacy)
- [XCUIVoiceOverService](https://developer.apple.com/documentation/xcuiautomation/xcuivoiceoverservice), [distribution preparation](https://developer.apple.com/documentation/xcode/preparing-your-app-for-distribution), [dSYM UUIDs](https://developer.apple.com/documentation/xcode/adding-identifiable-symbol-names-to-a-crash-report).
- Paul Hudson: [AI-generated Swift code](https://www.hackingwithswift.com/articles/281/what-to-fix-in-ai-generated-swift-code), [SwiftUI agent skill](https://github.com/twostraws/SwiftUI-Agent-Skill), [Swift rules](https://raw.githubusercontent.com/twostraws/SwiftUI-Agent-Skill/main/swiftui-pro/references/swift.md); Kodeco [Swift style guide](https://raw.githubusercontent.com/kodecocodes/swift-style-guide/main/README.markdown)
