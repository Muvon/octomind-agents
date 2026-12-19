---
name: programming-java
title: "Java Coding Standards: Records, Threads and Errors"
description: "Java coding standards: records, sealed types, pattern matching, virtual threads, failure handling and tests. Use when writing Java in Maven or Gradle."
license: Apache-2.0
compatibility: "Requires the project's JDK and Maven or Gradle; guidance distinguishes Java 17, 21, 25, and later feature releases."
rules:
  - match((?i)(^|\b(please|you|lets|let's|to|and|then)\s+)(implement|refactor)\w*\b|\b(compil(e|es|ed|er|ing|ation)|build\s+(error|fail\w*|break\w*)|panic\w*|stack\s*trace|traceback|segfault|unit\s+tests?|(fix|debug)\s+(the\s+|this\s+|a\s+)?(bug|build|crash|error|test|failure)s?|write\s+(a\s+|the\s+)?(function|test|module|class|method|struct)|add\s+(a\s+|an\s+)?(function|method|endpoint|field|test)|\w+\.(java))\b) file(pom.xml)
  - match((?i)(^|\b(please|you|lets|let's|to|and|then)\s+)(implement|refactor)\w*\b|\b(compil(e|es|ed|er|ing|ation)|build\s+(error|fail\w*|break\w*)|panic\w*|stack\s*trace|traceback|segfault|unit\s+tests?|(fix|debug)\s+(the\s+|this\s+|a\s+)?(bug|build|crash|error|test|failure)s?|write\s+(a\s+|the\s+)?(function|test|module|class|method|struct)|add\s+(a\s+|an\s+)?(function|method|endpoint|field|test)|\w+\.(java))\b) file(build.gradle)
  - content(java)
---

## Overview

Use when writing or reviewing Java. The release the build compiles for, the framework, the build tool and the formatter are fixed inputs.

## Mental model

Model data as data: a record per value, a sealed interface per closed set of alternatives, and a pattern `switch` over them, so the compiler reports a forgotten case. Validate data where it enters, then rely on the type. Give every mutable value, resource and concurrent task one owner. Virtual threads make threads cheap; connections, memory and downstream capacity stay scarce.

## Version gate

As of 2026-12: JDK 27 (GA 2026-09-15, latest update 27.0.1.1 from 2026-11-17) is the current feature release and Java 25 is the latest LTS. Oracle plans the next LTS, Java 29, for September 2027.

Before choosing syntax or APIs, read the release the build compiles for: `maven.compiler.release` in Maven, the toolchain `languageVersion` or the compile task's `release` property in Gradle, then CI images and deployment constraints. A newer local JDK does not authorize raising that release, adding `--enable-preview`, or changing other settings. `--release` rejects APIs the target release lacks; `-source` and `-target` do not, so under those check each API's `Since` tag.

| Minimum release | What becomes usable or changes |
|---|---|
| 17 (LTS) | Records, sealed types, text blocks, `instanceof` patterns, `Stream.toList()` |
| 18 | UTF-8 is the default charset; finalization is deprecated for removal |
| 19 | `ExecutorService.close()` |
| 21 (LTS) | Record patterns, pattern `switch` with `case null` and `when` guards, virtual threads, sequenced collections (`getFirst`, `getLast`, `reversed`) |
| 22 | Unnamed variables and patterns (`_`); Foreign Function and Memory API |
| 23 | Markdown documentation comments (`///`) |
| 24 | Stream gatherers (`Gatherers.windowFixed`, `windowSliding`, `fold`, `scan`, `mapConcurrent`); `synchronized` no longer pins virtual threads; Security Manager permanently disabled; run-time warnings for JNI and `sun.misc.Unsafe` memory access |
| 25 (LTS) | Scoped values, flexible constructor bodies (validate arguments before `super(...)`), module import declarations, compact source files |
| 26 | HTTP/3 in `HttpClient`, opt-in through `HttpClient.Version.HTTP_3`; `Process` is `AutoCloseable`; `Thread.stop` and the Applet API removed; run-time warning when deep reflection mutates a `final` field (a later release throws) |
| 27 | No new permanent language feature. G1 is the default collector in every environment; compact object headers on by default; `ThreadPoolExecutor.finalize()`, `-noverify` and `-Xverify:none` removed |

Still preview in JDK 27: structured concurrency (seventh preview), primitive types in patterns (fifth), lazy constants (third), PEM encodings (third). A class file that uses a preview feature loads only with `--enable-preview`, and the next JDK's compiler need not accept the source: `StructuredTaskScope` replaced its constructors with static factory methods in JDK 25 and changed the typing of `join()` in JDK 27. Use a preview API only where the build already enables preview. JEP 543 finalizes structured concurrency in JDK 28 (GA planned 2027-03-09).

Module imports and compact source files suit scripts and prototypes; Google Java Style bans module imports.

## Types and data

- Do not turn an existing class into a record, or add a record beside it, when its `equals`, state or lifecycle would change.
- Records are shallowly immutable. Copy a mutable component in the compact constructor. `List.copyOf` takes a snapshot and rejects a null list and null elements. `Collections.unmodifiableList` is a live view of the list it wraps.
- Record equality compares each reference component with `Objects.equals`, so an array component compares by identity. Use a `List` component, or write `equals` and `hashCode`.
- In a compact constructor assign to and read the parameter. Assigning the field is a compile error, and the accessor reads a field that is not set yet.
- Validate in the record constructor when the rule holds for every instance, otherwise at the boundary that received the data.
- Switch over a sealed type or every constant of an enum without `default`. A `default` branch stops the compiler from reporting a variant added later.
- `default` does not match `null`: a `switch` lacking `case null` throws `NullPointerException` for a null selector. Add `case null` only where null is valid input.
- For an expected outcome with several shapes (found, missing, ambiguous) return a sealed result type instead of throwing or returning null.
- `Optional` is for return types. Never return a null `Optional`, avoid comparing one with `==`, and call `orElseThrow()` instead of `get()`. Keep an outage distinct from absence: do not return `Optional.empty()` after catching a failed call.
- `Stream.toList()` returns an unmodifiable list. Before replacing `collect(Collectors.toList())` with it, check that no caller mutates the result.
- `BigDecimal.equals` also compares scale, so 2.0 is not equal to 2.00; compare values with `compareTo`.
- Where the project uses JSpecify, `@NullMarked` on a package or module makes unannotated types non-null, so annotate only what may be null. The annotations are type-use: `private @Nullable String name`, `Object @Nullable [] items`. `@NullMarked` on package `com.foo` does not cover `com.foo.bar`. Spring Framework 7 deprecates its own nullness annotations in favor of JSpecify.

## Concurrency

- Virtual threads raise the throughput of blocking, thread-per-request code. They do not run code faster and are not for long CPU-bound work. An application that never has 10,000 of them is unlikely to benefit.
- Start one virtual thread per task and never pool them: open `Executors.newVirtualThreadPerTaskExecutor()` in try-with-resources; `close()` waits for the submitted tasks.
- Limit access to a scarce resource with a `Semaphore`, not a thread pool's size.
- Do not cache expensive objects in a `ThreadLocal` under virtual threads: each task has its own thread, so nothing is reused. Share an immutable object such as a `DateTimeFormatter`.
- Write plain blocking code on a virtual thread instead of `CompletableFuture` chains. Keep `CompletableFuture` where an existing API is already asynchronous.
- On 24 and later choose between `synchronized` and `java.util.concurrent.locks` by fit; do not rewrite existing `synchronized` to locks only to avoid pinning. On 21 to 23 a virtual thread that blocks inside `synchronized` pins its carrier. Native and foreign calls still pin; find them with the JFR event `jdk.VirtualThreadPinned` (`jdk.tracePinnedThreads` has no effect from 24).
- A scoped value passes unchanging data one way, from a caller to its callees: `ScopedValue.where(KEY, value).run(...)`. Keep `ThreadLocal` where a callee sets data for a distant caller.
- Give every submitted task an owner that reads its result: a discarded `Future` hides the task's exception. Set deadlines and cancel work nobody waits for. Executor shutdown is not a request timeout.
- Do not run blocking I/O or shared mutation in a parallel stream.
- Handle `InterruptedException` in its own clause. Propagate it, or restore the flag with `Thread.currentThread().interrupt()` before translating it. Do not retry interrupted work.

## Failure, time and text

- Use try-with-resources for everything closeable the code opens, including a stream that wraps a resource and, on 26 and later, a `Process`.
- When translating an exception, pass the caught one as the cause. Prefer logging or rethrowing to `printStackTrace()`. An empty catch block needs a comment saying why; on 22 and later name the unused exception `_`.
- Translate exceptions into API outcomes once, at the boundary. Retry only an identified transient failure, bounded, on an operation that is safe to repeat. An empty collection, zero or a stale cache entry is a fallback only when the contract permits it.
- Pass a `Clock` into code that needs the current time, and an explicit `ZoneId` to `java.time` calls that would otherwise use the system zone.
- Pass a `Locale` to `toLowerCase` and `toUpperCase`. Pass a charset explicitly while the build compiles for a release below 18.
- Parameterize SQL and keep transaction ownership explicit. With an ORM, inspect query shape and lazy-loading boundaries before changing persistence code.

## Defaults of generated code to undo

Studies of machine-written Java (Sonar, Veracode, ChatGPT) report these habits. Undo each:

- Generic exceptions thrown or caught: throw the specific type the codebase defines and catch only what this code can handle.
- Resources left open on some path.
- Dead code: delete unused variables, parameters, helpers and empty classes.
- APIs and cryptographic primitives remembered from older code: confirm each against the Javadoc of the project's release. Deprecated examples: `finalize()` (use try-with-resources, or `java.lang.ref.Cleaner` for long-lived resources), `new URL(...)` (parse with `URI`, call `toURL()`), `sun.misc.Unsafe` memory access (use `VarHandle`).
- Superseded: JNI by the Foreign Function and Memory API where the minimum version allows it.
- Hard-coded passwords, unchecked file paths and unencoded output: read secrets from configuration, validate paths, encode output.
- Style: one variable per declaration, no reassigned parameters, for-each where the index is unused, no public fields, interface types such as `List` in declarations.

## Tooling and tests

- Do not add Error Prone, NullAway or a JUnit migration as a side effect. JUnit 6 (6.1.3 as of 2026-08) requires Java 17 and deprecates the Vintage engine for JUnit 4 tests.
- Benchmark with JMH: return the computed value so the JIT cannot eliminate the work, keep forking on, and run outside the IDE, where results are less reliable.
- Test observable results, real database semantics, and cancellation where affected.

## Example

Closed outcomes, Java 21 or later:

```java
import java.util.List;

record User(String name) {}

sealed interface Lookup {
    record Found(User user) implements Lookup {}
    record Missing() implements Lookup {}
    record Ambiguous(List<User> candidates) implements Lookup {
        Ambiguous {
            candidates = List.copyOf(candidates); // snapshot; null elements rejected
        }
    }

    static String describe(Lookup result) {
        return switch (result) {
            case Found(User user) -> user.name();
            case Missing() -> "no match";
            case Ambiguous(List<User> candidates) -> candidates.size() + " matches";
            // no default: a new variant must fail compilation here
        };
    }
}
```

## Checklist

- [ ] Syntax and APIs fit the release the build compiles for; no preview feature or build setting was added.
- [ ] Each `switch` over a sealed type or enum is exhaustive without `default`; null input has an explicit decision.
- [ ] Mutable components are copied; resources, tasks and futures have an owner.
- [ ] Absence, failure, timeout and cancellation stay distinguishable; causes are preserved.
- [ ] No generic exception, dead code, deprecated API or hard-coded secret was added.
- [ ] Relevant checks were run when authorized; unexecuted checks are reported.

## References

- Releases: [JDK 27](https://openjdk.org/projects/jdk/27/), [JDK 28](https://openjdk.org/projects/jdk/28/), [27 notes](https://www.oracle.com/java/technologies/javase/27-relnote-issues.html), [26 notes](https://www.oracle.com/java/technologies/javase/26-relnote-issues.html), [roadmap](https://www.oracle.com/java/technologies/java-se-support-roadmap.html), [language changes](https://docs.oracle.com/en/java/javase/27/language/java-language-changes-summary.html)
- Build: [javac](https://docs.oracle.com/en/java/javase/27/docs/specs/man/javac.html), [Maven](https://maven.apache.org/plugins/maven-compiler-plugin/examples/set-compiler-release.html), [Gradle](https://docs.gradle.org/current/userguide/building_java_projects.html), [JEP 12](https://openjdk.org/jeps/12)
- Language: [JEP 395](https://openjdk.org/jeps/395), [JEP 441](https://openjdk.org/jeps/441), [JEP 500](https://openjdk.org/jeps/500), [data-oriented programming](https://www.infoq.com/articles/data-oriented-programming-java/)
- Contracts: [Record](https://docs.oracle.com/en/java/javase/27/docs/api/java.base/java/lang/Record.html), [List](https://docs.oracle.com/en/java/javase/27/docs/api/java.base/java/util/List.html), [Optional](https://docs.oracle.com/en/java/javase/27/docs/api/java.base/java/util/Optional.html), [Stream](https://docs.oracle.com/en/java/javase/27/docs/api/java.base/java/util/stream/Stream.html), [Clock](https://docs.oracle.com/en/java/javase/27/docs/api/java.base/java/time/Clock.html), [URL](https://docs.oracle.com/en/java/javase/27/docs/api/java.base/java/net/URL.html)
- Concurrency: [virtual threads](https://docs.oracle.com/en/java/javase/27/core/virtual-threads.html), [JEP 444](https://openjdk.org/jeps/444), [JEP 491](https://openjdk.org/jeps/491), [JEP 506](https://openjdk.org/jeps/506), [JEP 543](https://openjdk.org/jeps/543)
- Retired APIs: [JEP 421](https://openjdk.org/jeps/421), [JEP 472](https://openjdk.org/jeps/472), [JEP 498](https://openjdk.org/jeps/498)
- Checks: [Error Prone](https://errorprone.info/bugpatterns), [Google style](https://google.github.io/styleguide/javaguide.html), [JSpecify](https://jspecify.dev/docs/user-guide/), [Spring](https://docs.spring.io/spring-framework/reference/core/null-safety.html), [JUnit](https://docs.junit.org/current/release-notes/), [JMH](https://github.com/openjdk/jmh)
- Generated code: [Sonar study](https://arxiv.org/html/2508.14727), [Sonar summary](https://www.sonarsource.com/blog/the-coding-personalities-of-leading-llms/), [ChatGPT study](https://arxiv.org/pdf/2307.12596), [Veracode](https://www.veracode.com/blog/genai-code-security-report/)
