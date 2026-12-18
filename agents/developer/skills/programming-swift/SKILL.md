---
name: programming-swift
title: "Swift Best Practices: Concurrency, Actors, Packages"
description: "Swift best practices: concurrency, actor isolation, task cancellation, API design, Swift Package Manager and tests. Use when writing or reviewing Swift."
license: Apache-2.0
compatibility: "Requires the project's Swift toolchain; newer features are gated by compiler, language mode, and target platform."
capabilities: programming-swift
rules:
  - match((?i)(^|\b(please|you|lets|let's|to|and|then)\s+)(implement|refactor)\w*\b|\b(compil(e|es|ed|er|ing|ation)|build\s+(error|fail\w*|break\w*)|panic\w*|stack\s*trace|traceback|segfault|unit\s+tests?|(fix|debug)\s+(the\s+|this\s+|a\s+)?(bug|build|crash|error|test|failure)s?|write\s+(a\s+|the\s+)?(function|test|module|class|method|struct)|add\s+(a\s+|an\s+)?(function|method|endpoint|field|test)|\w+\.(swift))\b) file(Package.swift)
  - match((?i)\b(?:swift\s+(?:code|packages?|compiler|language|concurrency|actors?|tests?|toolchain|functions?|types?|structs?|protocols?|modules?|\d+(?:\.\d+)*|on\s+linux)|(?:write|debug|compile|refactor|migrate|implement|fix|review|build)\b.{0,40}\b(?:in|using)\s+swift|\w+\.swift)\b)
  - match((?i)\b(?:fix|debug|review|migrate|explain|resolve|audit)\s+(?:(?:a|an|the|our)\s+)?(?:@?(?:mainactor|sendable|preconcurrency)|@concurrent|swift\s+6|actor\s+(?:isolation|reentrancy)\s+(?:in|using)\s+swift)\b)
  - match((?i)\b(?:fix|debug|review|migrate|explain|resolve|audit)\s+(?:(?:a|an|the|our)\s+)?actor\s+(?:isolation|reentrancy)\b) file(Package.swift)
---

## Overview

Use for Swift language, standard library, concurrency and package work; UI frameworks, persistence and distribution belong to their platform context. As of December 18, 2026, Swift.org lists standalone Swift 6.4.3 for macOS (November 19). Xcode 27.3 (27C47) bundles Apple Swift 6.4.4 and the iOS and macOS 27.3 SDKs; use `xcrun swiftc -version` to check the compiler selected by Xcode. Write for the project’s oldest supported compiler, language mode, SDK and runtime, not the newest one installed.

## Mental model

Ownership determines who may keep or mutate data; isolation determines who may access it now; structured concurrency determines who waits for work and who can cancel it. None substitutes for another. Trace the actual isolation and lifetime before fixing a compiler diagnostic.

## Settings that change what code means

Read these per target first; dependencies can differ.

- Record `swift --version`, Xcode’s `xcrun swift --version` where applicable, `swift-tools-version`, Swift language mode and deployment targets. A Swift 6 compiler can use Swift 5 mode; SwiftPM normally defaults a package whose tools version is 6.0 or later to Swift 6, subject to package/target settings. A tools-version bump affects which clients can build it.
- Read `SWIFT_STRICT_CONCURRENCY`, default isolation (6.2+), and enabled upcoming features. Default `MainActor` isolation applies to eligible declarations in that module, not all code it calls. Keep explicit public or cross-module contracts where needed; fixing an unrelated issue does not authorize changing these settings.
- An ordinary nonisolated async function uses the generic executor under SE-0338 semantics. With `NonisolatedNonsendingByDefault` (6.2+) it instead inherits the caller’s isolation; `nonisolated(nonsending)` says this explicitly. `@concurrent` (6.2+) explicitly runs on the generic executor. An actor-isolated async method runs on its own actor in either configuration.
- Check language features against release notes or the “Implemented” status in Swift Evolution. Check back deployment of library APIs separately from syntax and verify with the oldest supported toolchain/runtime, or say only the docs were checked.

## Stage a concurrency migration

1. With migration authorized, baseline builds/tests and diagnostics per module. In Swift 5 mode enable complete strict concurrency for one target at a time; distinguish your code from imported SDK and dependency annotations. Migrate a dependency leaf first when practical, updating its callers at the same boundary.
2. Fix ownership before annotations: put UI state on `MainActor`, give shared mutable state an actor or a small synchronized owner, and send snapshots/IDs across boundaries. Decide the actor contract of protocol requirements and callbacks; do not add a hop just to get a green build.
3. Use preconcurrency imports only for a known legacy module with a separately verified contract. Track the import and its removal condition; it is not a synchronization guarantee. Keep default actor isolation and other upcoming feature changes separate so diagnostic differences have one cause.
4. Flip the migrated module to Swift 6 mode, rebuild consumers and test cancellation, simultaneous calls and stale responses. Repeat module by module; do not suppress a warning globally to unblock a migration.

## What each version allows

- 6.0: opt-in Swift 6 language mode; typed throws; `Mutex` and `Atomic` in `Synchronization`; `sending` parameters and results; access levels on imports (`internal import`); Swift Testing.
- 6.1: `nonisolated` on types and extensions; trailing commas in tuples and in argument, parameter, generic and capture lists; `withTaskGroup` infers the child result type.
- 6.2: default MainActor isolation; `@concurrent`; `nonisolated(nonsending)`; isolated conformances (`@MainActor Equatable`); `isolated deinit`; `Task.immediate`; `InlineArray`; `Span`; opt-in strict memory safety.
- 6.3: `@c`, plus `@implementation` for a function declared in a C header; module selectors (`ModuleA::getValue()`); `Issue.record("...", severity: .warning)` and `try Test.cancel()`.
- 6.4: `withTaskCancellationShield`; `await` inside `defer`; `@diagnose(DeprecatedDeclaration, as: warning, reason: "...")`; `UniqueBox`, `UniqueArray` and `Iterable`; `XCTAssert` inside Swift Testing and `#expect` inside XCTest; Swift Build as SwiftPM's default build system.

Use `InlineArray`, `Span` and the unique containers for a demonstrated storage or borrowing need. Use `@diagnose` only when the diagnostic's cause is understood, and give the reason.

## Isolation and shared state

- Isolate a UI model or service consistently, rather than scattering actor annotations across related fields. A non-Sendable type can be used inside its owner’s isolation; crossing the boundary requires a Sendable value, a compiler-proven `sending` transfer with no remaining conflicting aliases, or an API that runs on the same isolation (for example an `isolated` parameter). Do not require `Sendable` when the API never transfers the value.
- Actors serialize isolated segments, not whole async calls. A suspension can let another call change state. Capture an immutable request and revalidate its generation or invariant after awaiting before committing; avoid suspending inside check-and-mutate sequences. Use a short synchronous `Mutex.withLock` critical section for a genuinely synchronous contract (Swift 6.0, iOS 18/macOS 15); never hold a blocking lock across `await`.
- Choose `@concurrent` for measured CPU-heavy async work that should not run on the caller actor; async I/O already suspends. A cooperative executor is not a blocking-I/O queue. Use an appropriate dedicated executor/queue or a native async API for genuinely blocking dependencies. Never bridge async back to sync by waiting on a semaphore.
- Protocols with synchronous nonisolated requirements cannot safely read actor state through a witness. Match the protocol’s actual isolation; if both sides are isolated, model that contract (isolated conformances since 6.2). A `nonisolated` witness is appropriate only if it can do its work without isolated state.
- `@unchecked Sendable` and `nonisolated(unsafe)` require a documented invariant covering every access. `MainActor.assumeIsolated` checks, it does not hop; use only on a synchronous boundary with a proven main-actor contract, not simply because a callback usually arrives there.

## Tasks, cancellation and cleanup

- Use `async let` for a fixed set of child operations or a task group for dynamic work. Both join children at scope exit; limit group fan-out by submitting a new child as one completes. Cancellation is cooperative: a scope still waits for cancelled children to exit; a “race against timeout” cannot guarantee prompt return if the loser ignores cancellation.
- `Task { }` is unstructured: it can inherit actor context, priority and task-local values, but not structured lifetime or parent cancellation. A task can outlive the handle; await `value` or handle errors in the task, and store the handle when the lifecycle owner needs cancellation. A thrown error is stored in the task result, not reported automatically. `Task.detached` also loses actor context and task-local inheritance; it is not an offloading default.
- Treat cancellation as expiry of interest, not a retryable failure. Propagate it from throwing APIs; at the UI boundary handle it without an error banner. Dependencies may report cancellation in their own error type. Check before publishing results and periodically in CPU loops; cancelling an awaiter does not automatically cancel an unstructured task it joined.
- Wrap callback APIs with a checked continuation only when you can guarantee exactly one resume. If cancellation and completion can race, synchronize token registration and completion in a small state machine: cancellation can arrive before the token exists, and a callback may run synchronously or more than once. For multiple values use a bounded AsyncStream, finish terminal paths and release the source in onTermination.
- On 6.4, `defer { await withTaskCancellationShield { await close() } }` permits bounded async cleanup despite the cancellation flag. Verify library/runtime availability; do not shield ordinary work or assume external I/O cannot fail inside a shield. On older compilers use explicit async cleanup on both success and failure paths.

## Ownership and interop

- A struct containing a mutable reference does not automatically have value semantics. Use synthesized conformances when correct; with custom copy-on-write, test independent copies and do not treat uniqueness as thread synchronization. Prefer plain value types until the API must model an exclusive resource.
- Use `borrowing`, `consuming` or a `~Copyable` handle only to express a real lifetime/transfer and only at the supported compiler floor. Use Span for scoped access to contiguous storage (6.2+) and the 6.4 C++20 std::span bridge when the header and toolchain support it. Never retain a borrowed view or an unsafe pointer past its owner/closure; copy if the callee needs to keep it.
- Audit each C/Objective-C/C++ boundary for nullable pointers, length, ownership, thread and callback contracts. Document who frees buffers or retains callback context and when callbacks stop. Inspect imported Swift signatures and headers; keep C++ interop and compiler mode consistent in consuming targets, and test the actual client and cleanup paths. Bridge NSError without throwing away its domain/code or underlying error.

## Values, errors and API design

- Use generics or `some P` when the concrete type is statically known. Use `any P` when the concrete type may vary at runtime; existential dispatch and storage can have a cost, so measure hot paths.
- Use untyped `throws` by default. Typed throws fits three cases: errors handled exhaustively inside one module or package, generic code that only passes through its caller's errors, and Embedded or allocation-free code. One error type today is not a reason: it blocks adding a second failure source.
- Do not hide a failure behind `try?`, a sentinel or an empty collection.
- A force unwrap or `try!` states a precondition the programmer regards as impossible; add a comment that says why. Do not use `fatalError` for a caller-handleable error.
- Document a computed property's complexity unless O(1).
- Read each API at its call site: argument labels carry the meaning, as in `remove(at:)` versus `remove(_:)`. Do not encode the label in the base name, as in `deleteTrack(at:)` beside `delete(track:)`.
- In a library, write `internal import` (6.0+) for a dependency that is not part of the public API, so no public declaration exposes it by accident.
- A library logs mainly at `debug` and `trace`, uses `warning` and `error` sparingly, and reports failures by throwing; the application decides what to log.

## Defaults of generated code to undo

Reviewers report these in machine-written Swift; replace each.

- `Task.sleep(nanoseconds:)` becomes `Task.sleep(for: .seconds(1))`.
- `DispatchQueue.main.async` added to get past a concurrency error becomes correct isolation.
- `@unchecked Sendable`, `Task.detached` or `MainActor.run` added to silence a diagnostic becomes an actor, a value type, a `sending` parameter or a `@MainActor` function called with `await`.
- `String(format: "%.2f", x)` becomes `x.formatted(.number.precision(.fractionLength(2)))` where the deployment target has it.
- An unfamiliar API is confirmed in the documentation or by compiling; invented APIs are a known failure.
- Many types in one file become one primary type per file; large files lengthen builds.
- Replace sleeps used for synchronization with an awaited completion, controlled clock or explicit signal. A confirmation counts events during its closure; it does not wait for work that outlives it.
- A hand-written memberwise `init`, `Equatable`, `Hashable` or `Codable` conformance, or a `CodingKeys` enum whose cases match the property names, becomes the compiler-synthesized one; write it by hand only when it must behave differently.

## Packages and tests

- Preserve the dependency manager and target layout; add a target only for an independently testable boundary.
- Do not hardcode the build output path: Swift Build, the default from 6.4, writes elsewhere; ask `swift build --show-bin-path`. If a package fails only on 6.4, compare with `--build-system native` and report the difference instead of keeping the fallback.
- Follow the existing test framework; do not migrate tests for syntax. Before 6.4, an `XCTAssert` helper called from a Swift Testing test does not report its failure, so do not mix the two there.
- In Swift Testing, a suite's `init` replaces `setUp` and a class or actor suite's `deinit` replaces `tearDown`; `try #require(x)` replaces `XCTUnwrap`; use `confirmation()` to count callbacks within an awaited operation. It does not wait like an XCTest expectation: make the code under test `async` or await its task handle inside the confirmation closure.
- Run `swift test` (or the project’s focused `swift test --filter …`) under the supported toolchains; add `swift build -c release` when changing compiler/runtime-sensitive or performance code. For an Xcode target run its existing scheme/test plan on a listed destination, not a synthesized scheme. Verify packaged library clients when changing public isolation or ownership.
- Run `swift test --sanitize=thread` on a supported configuration when synchronization changes, and Address Sanitizer for affected unsafe bridges where supported. Sanitizers cover executed paths only; exercise overlap, malformed input/buffer edges, duplicate callbacks and cancellation before/during completion. Maintain explicit tests for actor reentrancy, which is not a data race.

## Example

An actor checks whether a result is still current before committing it, even if earlier work ignored cancellation:

```swift
actor LatestValue {
    private var generation = 0
    private(set) var value: Int?

    func replace(using fetch: @Sendable () async throws -> Int) async throws {
        generation += 1
        let request = generation
        let next = try await fetch()
        try Task.checkCancellation()
        guard request == generation else { return }
        value = next
    }
}
```

Test by holding the first fetch on a controllable signal, completing the second, then releasing the first. Assert the second result remains; also test a cancelled fetch that returns normally and a real error.

## Checklist

- [ ] Compiler, language mode, default isolation, features and deployment target were checked per module and changed only as requested.
- [ ] Every feature used exists in the project's minimum Swift version.
- [ ] Every task, continuation and stream has an owner, a cancellation path and an error path.
- [ ] Absence, cancellation and failure remain distinct.
- [ ] No unchecked annotation, detached task or GCD hop was added to silence a diagnostic.
- [ ] Checks run and checks skipped are stated.

## References

- Swift release posts: [6.4](https://www.swift.org/blog/swift-6.4-released/), [6.3](https://www.swift.org/blog/swift-6.3-released/), [6.2](https://www.swift.org/blog/swift-6.2-released/), [6.1](https://www.swift.org/blog/swift-6.1-released/), [6.0](https://www.swift.org/blog/announcing-swift-6/); [release list](https://www.swift.org/install/macos/); [Xcode compiler and language modes](https://developer.apple.com/xcode/system-requirements)
- [SwiftPM 6.4 release notes](https://docs.swift.org/latest/documentation/packagemanagerdocs/6.4/)
- [Swift 6 migration guide](https://www.swift.org/migration/documentation/swift-6-concurrency-migration-guide/incrementaladoption/) and its [source](https://github.com/swiftlang/swift-migration-guide/tree/main/Guide.docc)
- [NonisolatedNonsendingByDefault](https://docs.swift.org/compiler/documentation/diagnostics/nonisolated-nonsending-by-default/)
- [Concurrency in The Swift Programming Language](https://docs.swift.org/swift-book/documentation/the-swift-programming-language/concurrency/)
- Proposals: [SE-0335](https://github.com/swiftlang/swift-evolution/blob/main/proposals/0335-existential-any.md), [SE-0409](https://github.com/swiftlang/swift-evolution/blob/main/proposals/0409-access-level-on-imports.md), [SE-0413](https://github.com/swiftlang/swift-evolution/blob/main/proposals/0413-typed-throws.md), [SE-0433](https://github.com/swiftlang/swift-evolution/blob/main/proposals/0433-mutex.md), [SE-0466](https://github.com/swiftlang/swift-evolution/blob/main/proposals/0466-control-default-actor-isolation.md), [SE-0491](https://github.com/swiftlang/swift-evolution/blob/main/proposals/0491-module-selectors.md), [SE-0493](https://github.com/swiftlang/swift-evolution/blob/main/proposals/0493-defer-async.md), [SE-0504](https://github.com/swiftlang/swift-evolution/blob/main/proposals/0504-task-cancellation-shields.md), [SE-0522](https://github.com/swiftlang/swift-evolution/blob/main/proposals/0522-source-warning-control.md), [ST-0021](https://github.com/swiftlang/swift-evolution/blob/main/proposals/testing/0021-targeted-interoperability-swift-testing-and-xctest.md)
- [API Design Guidelines](https://www.swift.org/documentation/api-design-guidelines/)
- [WWDC26 What’s new in Swift](https://developer.apple.com/videos/play/wwdc2026/262/), [WWDC25 Embracing Swift concurrency](https://developer.apple.com/videos/play/wwdc2025/268/), [SE-0461 executor semantics](https://github.com/swiftlang/swift-evolution/blob/main/proposals/0461-async-function-isolation.md), [safe C/C++ interoperability](https://www.swift.org/documentation/cxx-interop/safe-interop/).
- Matt Massicotte: [Problematic Swift Concurrency Patterns](https://www.massicotte.org/problematic-patterns), [Non-Sendable types](https://www.massicotte.org/non-sendable)
- Paul Hudson: [What to fix in AI-generated Swift code](https://www.hackingwithswift.com/articles/281/what-to-fix-in-ai-generated-swift-code), [Swift Concurrency Agent Skill](https://github.com/twostraws/Swift-Concurrency-Agent-Skill)
- Swift Server Workgroup: [incubation process](https://www.swift.org/sswg/incubation-process.html), [log levels](https://www.swift.org/documentation/server/guides/libraries/log-levels.html)
- swift-format [UseSynthesizedInitializer](https://github.com/swiftlang/swift-format/blob/main/Documentation/RuleDocumentation.md#usesynthesizedinitializer)
- [Migrating a test from XCTest](https://github.com/swiftlang/swift-testing/blob/main/Sources/Testing/Testing.docc/MigratingFromXCTest.md)
- SwiftLint [unhandled_throwing_task](https://realm.github.io/SwiftLint/unhandled_throwing_task.html)
