---
name: programming-kotlin
title: "Kotlin Best Practices: Coroutines, Flow and Nulls"
description: "Kotlin best practices: null safety, API shape, coroutine scopes, Flow and state, Android and Multiplatform boundaries. Use when writing Kotlin code."
license: Apache-2.0
compatibility: "Requires the project's Kotlin toolchain; JDK for JVM targets, Android SDK for Android, platform tools for Native targets."
rules:
  - match((?i)(^|\b(please|you|lets|let's|to|and|then)\s+)(implement|refactor)\w*\b|\b(compil(e|es|ed|er|ing|ation)|build\s+(error|fail\w*|break\w*)|panic\w*|stack\s*trace|traceback|segfault|unit\s+tests?|(fix|debug)\s+(the\s+|this\s+|a\s+)?(bug|build|crash|error|test|failure)s?|write\s+(a\s+|the\s+)?(function|test|module|class|method|struct)|add\s+(a\s+|an\s+)?(function|method|endpoint|field|test)|\w+\.(kt|kts))\b) file(build.gradle.kts)
  - match((?i)(^|\b(please|you|lets|let's|to|and|then)\s+)(implement|refactor)\w*\b|\b(compil(e|es|ed|er|ing|ation)|build\s+(error|fail\w*|break\w*)|panic\w*|stack\s*trace|traceback|segfault|unit\s+tests?|(fix|debug)\s+(the\s+|this\s+|a\s+)?(bug|build|crash|error|test|failure)s?|write\s+(a\s+|the\s+)?(function|test|module|class|method|struct)|add\s+(a\s+|an\s+)?(function|method|endpoint|field|test)|\w+\.(kt|kts))\b) file(settings.gradle.kts)
  - content(kotlin)
---

## Overview

Use for Kotlin implementation and review on JVM, Android, and Multiplatform. Follow the repository's architecture, lint rules, and toolchain.

## Mental model

Nullability describes absence, read-only types describe who may mutate, and coroutine scopes describe lifetime. These are separate contracts: `val`, `List`, and `suspend` do not by themselves guarantee immutable data, thread safety, or background execution. `CancellationException` is the signal that stops a coroutine, not a failure; catching it broadly keeps cancelled work running.

## Version gate

As of 2026-12: Kotlin 2.5.0 is the stable release (2 December 2026) and kotlinx.coroutines is at 1.11.0. Before choosing syntax, read the project's Kotlin, language, API, JVM target, Gradle, and Android Gradle plugin (AGP) versions. A newer machine toolchain does not authorize raising the minimum version, changing project settings, or adding compiler flags.

What the project's minimum version allows:

- 2.2.0: guard conditions in `when`, non-local `break` and `continue`, multi-dollar interpolation (`$$"..."`), `Base64` and `HexFormat`.
- 2.3.0: nested type aliases; `when` exhaustiveness that counts earlier checks and returns; `return` in an expression body that declares its return type; `kotlin.time.Clock` and `kotlin.time.Instant`.
- 2.3.20: context receivers no longer compile. Overloads that differ only by context parameters are ambiguous.
- 2.4.0: context parameters, explicit backing fields, the `@all:` annotation target, and new annotation defaulting (constructor parameter, then property, then field). `kotlin.uuid.Uuid` is stable except `generateV4()` and `generateV7()`. `-language-version=1.9` and the K1 compiler are removed.
- 2.5.0: name-based destructuring `(val name, val age) = person`; the unused return value checker runs by default; `@IntroducedAt`; Kotlin/Wasm is stable. `-language-version` 2.0 and 2.1 are rejected, a compiler JDK below 17 is an error, Gradle 8.14 to 9.8.1 is the fully compatible range with AGP 8.8.2 or later, and the `kotlin-android` plugin is deprecated in favor of AGP 9 built-in Kotlin.

Experimental in 2.5.0: explicit context arguments, companion blocks, full value classes, `onTrue` and `ifOrNull`. Not in the 2.5.0 stable list: check before use: collection literals, `getOrElseIfMissing`, `allDistinct`, `StackTraceRecoverable`.

Consequences:

- From 2.5.0 ignoring the result of most standard-library calls warns. Use the value, or write `val _ = call()` when dropping it is intended.
- Annotation defaulting decides where a bare annotation lands. For a Java framework reading the field or getter, write `@field:`, `@get:`, or `@all:`.
- Positional destructuring binds by constructor order, so a reordered data class swaps values silently. Use the name-based form where the version allows.
- Constructors cannot declare context parameters; ordinary dependencies stay constructor parameters.
- From 2.4.0, `val state: StateFlow<T> field = MutableStateFlow(initial)` replaces the private `_state` pair. Below it, keep the pair and expose `asStateFlow()`.

## Defaults of generated code to undo

JetBrains' guidance for coding agents lists these default model mistakes in Kotlin:

- `catch (e: Exception)` or `runCatching` around suspending calls swallows cancellation. Catch the specific type, or re-check cancellation first as in the Example. Never catch `Throwable`.
- `async { a() }.await()` followed by another runs sequentially. Start every `async` inside one `coroutineScope`, then await.
- A public `MutableStateFlow` or `MutableSharedFlow` lets every caller write. Expose `StateFlow` or `SharedFlow`.
- `flow { withContext(io) { emit(x) } }` fails at runtime. Emit in the collector's context and apply `flowOn`, which moves only the operators above it.
- `runBlocking` inside a suspend function blocks the thread. Keep it to `main` and tests.
- `GlobalScope`, or a local `CoroutineScope(...)` that nobody cancels, leaks work. Use `coroutineScope { }` or an injected scope.
- `first()` or `single()` on a hot flow suspends forever when nothing arrives. Add a timeout.
- `!!` on a value that can be null. Use `requireNotNull(x) { "reason" }`, a real default, or a nullable type.
- A `data class` for an entity with identity. Its equality changes when a field is mutated, which breaks sets and maps.
- Spring or JPA classes without the `plugin.spring` and `plugin.jpa` compiler plugins: final classes cannot be proxied and entities lack a no-arg constructor.
- `Dispatchers.Main` or `Dispatchers.IO` in common Multiplatform code.

Also common in generated code:

- Nested scope functions. Prefer named arguments and small functions; use `let`, `apply`, and `also` only when their receiver and result remain obvious.
- Extensions that hide I/O behind property-like access, such as `val Customer.orderCount get() = OrderDao.countByCustomer(id)`. Extensions should reveal domain vocabulary; make a call that does I/O a function.
- `asSequence()` by habit. Use plain collections until laziness or fewer intermediate lists helps the actual workload; sequences are not automatically faster.
- A loop that updates a mutable variable or collection. Use the standard-library function that names the intent: `groupBy`, `associate`, `partition`, `sumOf`, `zipWithNext`, `windowed`, `chunked`.

## Values, errors, and API shape

- `val` fixes the reference, not the contents. `List<T>` is a read-only view that may alias mutable storage; snapshot at ownership boundaries. Data-class `copy()` is shallow and skips secondary constructors and factories, so put invariants in `init`.
- Model closed outcomes as sealed types and match them with `when` without `else`, so a new case fails compilation instead of falling into the default.
- Exceptions report logic errors: `require` for arguments, `check` for state, with a message that includes the offending value unless it is secret. For an expected failure return `null` when there is one cause and a sealed result when there are several. Call `toIntOrNull()` or `getOrNull()` instead of catching the throwing variant.
- Do not use `?: emptyList()`, `getOrDefault`, or `runCatching` to turn parsing or network failures into valid-looking data.
- Declare the Kotlin type on every public function or property whose value comes from Java; an inferred platform type moves the null failure to a distant caller.
- Replace a `Boolean` parameter with two functions or an enum. At call sites name `Boolean` arguments and adjacent arguments of one type.
- In a published library, use explicit API mode and explicit return types. Adding a parameter, even with a default, or narrowing a return type breaks binary compatibility; add an overload or `@IntroducedAt`. Keep data classes out of the public API: each new property changes the constructor and `copy` signatures. Raising the language or API version drops consumers on older compilers or standard libraries.
- Give exceptions that cross coroutines a constructor taking only a message, a cause, or both, so stack trace recovery can copy them.

## Coroutines

- A suspending function does not block its caller. The class that does blocking work moves it with `withContext(dispatcher)`; callers and already-suspending APIs need no wrapper. Take dispatchers as constructor parameters with defaults so tests can replace them.
- A `suspend` function returns when its work is done. An extension on `CoroutineScope` returns immediately and keeps working. Never combine the two. A function that returns `Flow` is not `suspend`; move its setup into the flow builder.
- Launch into a scope whose owner cancels it. For work that must outlive the caller, launch in an injected long-lived scope and `join()` it.
- Do not pass `Job()` or `SupervisorJob()` to a coroutine builder such as `launch` or `async`: it cuts the parent-child link, and kotlinx.coroutines 1.11.0 marks it as deprecated. Use `supervisorScope` when one child may fail without cancelling its siblings, and handle each failure inside the child.
- A `CoroutineExceptionHandler` works only on a root `launch` or one launched directly in a `supervisorScope`. On other child coroutines and on `async` it is never called; `async` stores the failure until `await`.
- `withTimeout` throws a `CancellationException` subtype, which the parent treats as normal cancellation. When a timeout is a failure, use `withTimeoutOrNull(...) ?: error(...)`. A timeout does not stop blocking JVM code; wrap that in `runInterruptible`.
- Loops that never suspend call `ensureActive()` or `yield()`. Suspending cleanup in `finally` needs `withContext(NonCancellable)`; put only cleanup there. Close a resource in a `finally` outside the `withContext` that produced it, because cancellation discards the returned value.
- To cap concurrent blocking calls on one resource, use `Dispatchers.IO.limitedParallelism(n)`; that view is not restricted by the shared IO limit.
- Await every `async` result and bound fan-out when the input is unbounded.

## Flow and state

- `StateFlow` conflates by `equals`: an object mutated in place is not emitted, and slow collectors skip intermediate values. Change state with `update { it.copy(...) }`; `value = value.copy(...)` loses concurrent writes.
- `SharedFlow` is not event storage. With no subscriber only replay values survive and `emit` returns at once; with `replay` above zero a new subscriber receives old events. When losing an outcome is incorrect, model it as state. On Android, ViewModel events become UI state updates.
- `callbackFlow` ends with `awaitClose { unregister() }`; without it the builder throws. Choose buffer and overflow explicitly; never drop business-critical values silently.
- For screen-scoped derived state use `stateIn(scope, SharingStarted.WhileSubscribed(5_000), initial)`, which keeps the upstream alive across a configuration change.

## Platform boundaries and verification

- Android: collect with `collectAsStateWithLifecycle` in Compose or `repeatOnLifecycle` in Views, never with a bare `launch` or `launchIn`, which runs while the view is hidden. The ViewModel starts coroutines and exposes state; lower layers expose suspend functions and flows. Keep working Views code.
- Multiplatform: express a platform difference as a common interface with an `expect` factory function or an injected implementation; an `expect class` where an interface is enough is not recommended. For the Android target use the `com.android.kotlin.multiplatform.library` plugin with an `android` block on AGP 9 or later, or for new projects; on AGP 8.x `androidTarget` still works. The `macosX64`, `tvosX64`, and `watchosX64` targets are errors in 2.5.0, and watchOS and tvOS support is Beta. Check each library's supported targets.
- Build: follow the existing serialization, formatting, and test libraries. Prefer KSP over kapt when the processor supports it. Run configured `detekt` and `ktlint` tasks and fix new findings rather than suppressing them.
- Tests: `runTest` skips delays only on dispatchers that share its scheduler, so pass `testScheduler` to `StandardTestDispatcher` or `UnconfinedTestDispatcher`; `withContext(Dispatchers.Default)` runs in real time. Start collectors that never finish in `backgroundScope`, or the test hangs until the 60-second timeout. Cover cancellation, late collectors, and errors.

## Example

A boundary that treats a timeout as a failure and keeps cancellation working:

```kotlin
suspend fun loadProfile(api: ProfileApi): Profile =
    try {
        // withTimeout would throw a CancellationException subtype that the parent ignores.
        withTimeoutOrNull(5.seconds) { api.fetch() } ?: error("profile fetch timed out")
    } catch (e: Exception) {
        // Rethrows only when this coroutine is cancelled; a CancellationException from
        // elsewhere (awaiting a cancelled Deferred) is handled as a failure.
        if (e is CancellationException) currentCoroutineContext().ensureActive()
        throw ProfileUnavailable(cause = e)
    }
```

Elsewhere, let failures propagate.

## Checklist

- [ ] Syntax and APIs fit the project's versions; no new flags or opt-ins.
- [ ] No broad catch or `runCatching` hides cancellation or a timeout.
- [ ] Every coroutine has an owner; dispatchers are injected.
- [ ] Mutable state is exposed read-only and changed through `update`.
- [ ] Absence and failure are distinct; fallback behavior is contractual.
- [ ] Relevant checks were run when authorized; skipped checks are stated.

## References

- [Kotlin releases](https://kotlinlang.org/docs/releases.html); what's new in [2.5.0](https://kotlinlang.org/docs/whatsnew25.html), [2.4.20](https://kotlinlang.org/docs/whatsnew2420.html), [2.4.0](https://kotlinlang.org/docs/whatsnew24.html), [2.3.20](https://kotlinlang.org/docs/whatsnew2320.html), [2.3.0](https://kotlinlang.org/docs/whatsnew23.html), [2.2.0](https://kotlinlang.org/docs/whatsnew22.html)
- [Unused return value checker](https://kotlinlang.org/docs/unused-return-value-checker.html), [context parameters](https://kotlinlang.org/docs/context-parameters.html), [destructuring](https://kotlinlang.org/docs/destructuring-declarations.html)
- [Coding conventions](https://kotlinlang.org/docs/coding-conventions.html) (see [loops](https://kotlinlang.org/docs/coding-conventions.html#loops)); library guidelines on [compatibility](https://kotlinlang.org/docs/api-guidelines-backward-compatibility.html), [predictability](https://kotlinlang.org/docs/api-guidelines-predictability.html), [readability](https://kotlinlang.org/docs/api-guidelines-readability.html), [debuggability](https://kotlinlang.org/docs/api-guidelines-debuggability.html), [simplicity](https://kotlinlang.org/docs/api-guidelines-simplicity.html)
- Coroutines: [cancellation](https://kotlinlang.org/docs/coroutines-cancellation.html), [exceptions](https://kotlinlang.org/docs/exception-handling.html), [flows](https://kotlinlang.org/docs/coroutines-flow.html), [withTimeout](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/with-timeout.html), [StateFlow](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/-state-flow/), [SharedFlow](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/-shared-flow/), [callbackFlow](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/callback-flow.html), [Dispatchers.IO](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-dispatchers/-i-o.html), [runTest](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-test/kotlinx.coroutines.test/run-test.html), [releases](https://github.com/Kotlin/kotlinx.coroutines/releases)
- Roman Elizarov: [suspending convention](https://elizarov.medium.com/blocking-threads-suspending-coroutines-d33e11bf4761), [explicit concurrency](https://elizarov.medium.com/explicit-concurrency-67a8e8fd9b25), [context and scope](https://elizarov.medium.com/coroutine-context-and-scope-c8b255d59055), [exceptions](https://elizarov.medium.com/kotlin-and-exceptions-8062f589d07)
- Android: [coroutine practices](https://developer.android.com/kotlin/coroutines/coroutines-best-practices), [StateFlow and SharedFlow](https://developer.android.com/kotlin/flow/stateflow-and-sharedflow), [UI events](https://developer.android.com/topic/architecture/ui-layer/events)
- Multiplatform: [expected and actual declarations](https://kotlinlang.org/docs/multiplatform/multiplatform-expect-actual.html), [platform stability](https://kotlinlang.org/docs/multiplatform/supported-platforms.html)
- detekt rule sets: [coroutines](https://detekt.dev/docs/rules/coroutines), [potential bugs](https://detekt.dev/docs/rules/potential-bugs)
- [JetBrains Kotlin policy and pitfalls for coding agents](https://github.com/JetBrains/junie-extensions/tree/main/extensions/kotlin-engineer)
