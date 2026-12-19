---
name: programming-swiftui
title: "SwiftUI and SwiftData App Implementation"
description: "Implements SwiftUI and SwiftData features: state ownership, navigation, accessible views, rendering performance, persistence and schema migration checks."
license: Apache-2.0
compatibility: "Requires the project's Swift toolchain and Apple SDK for the affected target; gate APIs at its minimum OS."
capabilities: programming-swift
rules:
  - match((?i)\b(?:build|implement|develop|debug|fix|test|profile|refactor|migrate|update|optimi[sz]e|add)\s+(?:(?:a|an|the|our|existing|sectioned|native)\s+){0,3}(?:(?:ios|ipados|iphone|ipad|macos|mac\s+os|osx|mac)(?:(?:\s*,\s*(?:(?:and|or)\s+)?|\s+(?:and|or)\s+|\s*[/+&]\s*)(?:ios|ipados|iphone|ipad|macos|mac\s+os|osx|mac)){0,2}\s+)?(?:swiftui\b(?:\s+(?:app(?:lication)?s?|views?|screens?|widgets?|lists?|navigation|layouts?|state|rendering|previews?|code|tests?|implementation)\b|[.!?]?\s*$)|(?:swiftdata|navigationstack|navigationsplitview|schemamigrationplan|modelcontext|modelactor)\b))
  - match((?i)\breview\s+(?:(?:a|the|our)\s+)?(?:swiftui|swiftdata)\s+(?:code|tests?|implementation)\b|\b(?:swiftui|swiftdata)\s+(?:(?:previews?|rendering|saves?|migration)\s+)?(?:crash\w*|fail\w*|bugs?|errors?)\b)
---

## Overview

Use for implementing or fixing SwiftUI and SwiftData on Apple platforms, including packages that contain only shared UI or models. Keep platform scene handling, native bridges, entitlements and distribution in their platform context. Preserve a working UIKit/AppKit bridge, ObservableObject model or Core Data store unless migration is requested; a new SDK does not authorize a new architecture.

## Mental model

Identity decides when view storage lives or dies. Dependencies decide which bodies need updating. The same view value can be created repeatedly without creating a new lifetime. Navigation is modeled as data owned by a scene. SwiftData has a similar boundary: the container manages the store, while a context tracks one set of model instances and changes; it is not a global collection.

## Gates

- Read the target’s compiler, SDK, deployment target, isolation mode and supported destinations. Check symbol availability per platform before using it, and compile both branches if keeping a fallback.
- NavigationStack and NavigationSplitView start at iOS 16/macOS 13; Observation, SwiftData and the new onChange overloads start at iOS 17/macOS 14. Do not replace working older API paths with code the oldest supported destination cannot run.
- Liquid Glass APIs start at iOS/macOS 26. Use system chrome and controls before applying custom glass; test on both sides of a linked-SDK change.
- WWDC26: the new Document API, SwiftData sectioned queries and HistoryObserver are 27-generation features, not reasons to raise the deployment target. Verify the exact overload and OS. A history notification is a signal to fetch history, not a durable sync cursor or a replacement for conflict handling.

## State, identity and effects

| Value | Owner |
|---|---|
| Transient UI intent (selection, sheet, query) | Private @State at the lowest common ancestor |
| Observable model created by the view | Private @State; child reads the instance and uses @Bindable only where it needs bindings |
| ObservableObject created by the view on a legacy path | @StateObject; injected models use @ObservedObject or the existing environment object |
| Editable value owned by a parent | Binding for intentional two-way edits; otherwise pass a value or an action |
| Cross-screen service or session | Inject at the composition root; use environment for genuinely shared dependencies, not hidden screen state |

- Mark UI models @MainActor when the module does not infer it. Observation tracks reads; it neither serializes mutation nor moves work off the main actor. Use immutable values for worker results and commit them on the UI actor.
- Initialize state once in the declaration or via _property in init when it truly seeds a new identity. An init parameter does not reset existing state; edits that follow external changes need a binding, derived value or explicit reset. Keep initialization cheap even with Xcode 27’s State macro and never rely on init as an appearance event.
- Use stable domain IDs; never a UUID computed in body or the array offset for an editable/reorderable list. Use id(_:) only when deliberately discarding state. Put a condition in a modifier’s value when it changes appearance but not identity.
- Use .task(id:) for work owned by a view. Snapshot its input, handle failure separately from cancellation, and check cancellation and the current input before committing after an await. When successive requests for the same input are possible, compare a generation or task identity as well. Move expensive synchronous processing out of body, init and main-actor task segments.
- Bridge imperative views only where needed: create once per identity, reconcile in update, tear down observers/delegates, and avoid feeding delegate updates back into an update cycle.

## Navigation and layout

- Own a typed route path and split selection per window or scene, not in prefs or a global singleton. Put IDs and small parameters in routes, not model objects or sensitive data. Use a typed array for one route enum; reserve NavigationPath for a deliberate heterogeneous API.
- Place navigationDestination(for:) in the stack’s visible hierarchy outside lazy row content. A list row emits a value; the destination resolves it and handles missing or unauthorized content. Apply external routes only after validation. If persisting paths, decode a versioned representation, resolve IDs against current data and truncate invalid suffixes.
- Keep selection above compact/regular layout changes. Use NavigationSplitView where collapsing columns serves the workflow; test compact collapse, back and reselection. Represent a sheet by its optional payload, not independent Boolean and payload fields that can disagree.
- Prefer native Button/Toggle/Picker and intrinsic layout. Add names and values to icon-only or custom controls, preserve Dynamic Type, test VoiceOver order and keyboard focus, and use more than color for status. Respect Reduce Motion and Reduce Transparency; previews and automated audits do not replace a manual assistive-technology pass.
- Profile the same Release interaction before and after in Instruments. Use the SwiftUI instrument to identify long or frequent body updates and their causes, then Time Profiler/Swift Executors to distinguish CPU work from main-actor contention. Narrow observed inputs or cache measured expensive derivations at their owner; avoid adding Equatable or memoization speculatively. Derive filtered/sorted rows outside List and keep each ForEach iteration’s top-level row count constant where practical.

## SwiftData storage and migration

- Attach the ModelContainer at the right app/scene boundary. Use @Query for view-owned fetches, typed predicates and stable sort keys; bound large fetches and profile the real store. Prefer explicit save for operations that promise persistence, surface failures, and choose a rollback scope that does not undo unrelated pending edits in a shared context.
- The environment context is main-actor bound. Use a separate context owned by a @ModelActor for background writes and never hand live models across contexts/actors; pass committed identifiers or Sendable snapshots. Do not assume that putting @ModelActor on a type moves work off main. Its executor derives from the context created during initialization; if main-thread contention matters, create it away from main (for example a @concurrent factory on Swift 6.2+) and verify the trace. @concurrent does not make synchronous blocking I/O safe on the cooperative executor.
- Freeze every shipped version as a VersionedSchema; make the next schema explicit and supply ordered MigrationStages in a SchemaMigrationPlan. Use lightweight migration only for supported compatible edits (for example a rename with originalName). For a uniqueness constraint, deduplicate in willMigrate using the old schema and test the policy. Use didMigrate for new-schema work; if both old and new values must coexist, use an intermediate schema rather than assuming both are available in the same closure.
- Use immutable fixtures from each supported shipped version. Copy an actual on-disk store (including needed SQLite sidecars, or a clean closed-store export) into a fresh temporary directory, open with the new container, assert counts, keys, relationships and transformed values, then close and reopen. Test corrupt/unreadable input and data preservation on failure. In-memory stores test behavior, not upgrade. Never delete a store or silently fall back to memory after failure.
- For CloudKit, verify optional relationships, unsupported constraints and production schema restrictions against Apple’s current docs. Test offline changes, duplicate delivery, deletion and eventual convergence on a suitable test account; do not promote a production schema as a check.

## Examples

A typed path stays with its scene; destination lookup belongs to the destination, where a deleted note can be reported:

```swift
import SwiftUI

struct NotesScene: View {
    enum Route: Hashable { case note(UUID) }
    let notes: [NoteSummary]
    @State private var path: [Route] = []

    var body: some View {
        NavigationStack(path: $path) {
            List(notes) { note in
                NavigationLink(note.title, value: Route.note(note.id))
            }
            .navigationDestination(for: Route.self) { route in
                switch route {
                case let .note(id): NoteDetail(id: id)
                }
            }
        }
    }
}
```

`NoteSummary` is the app’s identifiable row value, and `NoteDetail` resolves the current record or shows a missing-data state. The example requires iOS 16/macOS 13.

For a schema migration, suppose V1 tags can share a name and V2 requires uniqueness. Seed two same-name tags that each have an attached note. In V1’s `willMigrate`, choose a deterministic survivor, reattach both notes and remove the duplicate before adding the constraint. After opening and reopening the migrated store, assert the expected surviving tag ID and both note relationships. Test that a fresh V2 store enforces the same invariant.

## Checklist

- [ ] Targets, compiler and SDK were checked; existing compatibility paths still compile.
- [ ] Each scene owns navigation; reorder, resize, back, incompatible restoration and repeat requests preserve the right state.
- [ ] Accessible names, focus, large text and reduced effects work; performance claims have a before/after trace.
- [ ] Every supported on-disk schema upgrades and reopens; a failing store is reported and preserved.
- [ ] Run model/route tests, then focused XCTest/XCUI journeys on applicable minimum and current runtimes. Name untested OS versions and migration fixtures.

## References

- Apple: [WWDC26 SwiftUI](https://developer.apple.com/videos/play/wwdc2026/269/), [WWDC26 SwiftData](https://developer.apple.com/videos/play/wwdc2026/274/), [WWDC26 Instruments](https://developer.apple.com/videos/play/wwdc2026/268/), [Demystify SwiftUI](https://developer.apple.com/videos/play/wwdc2021/10022/), [Demystify SwiftUI performance](https://developer.apple.com/videos/play/wwdc2023/10160/).
- Apple: [Migrating navigation](https://developer.apple.com/documentation/swiftui/migrating-to-new-navigation-types), [Observation migration](https://developer.apple.com/documentation/swiftui/migrating-from-the-observable-object-protocol-to-the-observable-macro), [modeling and migration](https://developer.apple.com/videos/play/wwdc2023/10195/), [CloudKit-backed stores](https://developer.apple.com/documentation/swiftdata/syncing-model-data-across-a-persons-devices), [accessibility audits](https://developer.apple.com/documentation/xcuiautomation/xcuiapplication/performaccessibilityaudit(for:_:)).
- Field guidance: [Matt Massicotte on ModelActor](https://www.massicotte.org/model-actor/), [Paul Hudson's SwiftUI review checklist](https://github.com/twostraws/SwiftUI-Agent-Skill), [Airbnb’s measured SwiftUI rendering patterns](https://airbnb.tech/uncategorized/understanding-and-improving-swiftui-performance/).
