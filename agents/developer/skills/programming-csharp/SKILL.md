---
name: programming-csharp
title: "C# Coding Standards: Types, Async and Data Access"
description: "C# and .NET coding standards: nullable contracts, async and disposal, hosting, EF Core data access, failures and tests. Use when writing .NET code."
license: Apache-2.0
compatibility: "Requires the project's modern .NET SDK and target framework; newer language/API features are version-gated."
rules:
  - match((?i)(^|\b(please|you|lets|let's|to|and|then)\s+)(implement|refactor)\w*\b|\b(compil(e|es|ed|er|ing|ation)|build\s+(error|fail\w*|break\w*)|panic\w*|stack\s*trace|traceback|segfault|unit\s+tests?|(fix|debug)\s+(the\s+|this\s+|a\s+)?(bug|build|crash|error|test|failure)s?|write\s+(a\s+|the\s+)?(function|test|module|class|method|struct)|add\s+(a\s+|an\s+)?(function|method|endpoint|field|test)|\w+\.(cs|csx))\b) file(*.sln)
  - match((?i)(^|\b(please|you|lets|let's|to|and|then)\s+)(implement|refactor)\w*\b|\b(compil(e|es|ed|er|ing|ation)|build\s+(error|fail\w*|break\w*)|panic\w*|stack\s*trace|traceback|segfault|unit\s+tests?|(fix|debug)\s+(the\s+|this\s+|a\s+)?(bug|build|crash|error|test|failure)s?|write\s+(a\s+|the\s+)?(function|test|module|class|method|struct)|add\s+(a\s+|an\s+)?(function|method|endpoint|field|test)|\w+\.(cs|csx))\b) file(*.csproj)
  - match((?i)(^|\b(please|you|lets|let's|to|and|then)\s+)(implement|refactor)\w*\b|\b(compil(e|es|ed|er|ing|ation)|build\s+(error|fail\w*|break\w*)|panic\w*|stack\s*trace|traceback|segfault|unit\s+tests?|(fix|debug)\s+(the\s+|this\s+|a\s+)?(bug|build|crash|error|test|failure)s?|write\s+(a\s+|the\s+)?(function|test|module|class|method|struct)|add\s+(a\s+|an\s+)?(function|method|endpoint|field|test)|\w+\.(cs|csx))\b) file(global.json)
  - match((?i)(^|\b(please|you|lets|let's|to|and|then)\s+)(implement|refactor)\w*\b|\b(compil(e|es|ed|er|ing|ation)|build\s+(error|fail\w*|break\w*)|panic\w*|stack\s*trace|traceback|segfault|unit\s+tests?|(fix|debug)\s+(the\s+|this\s+|a\s+)?(bug|build|crash|error|test|failure)s?|write\s+(a\s+|the\s+)?(function|test|module|class|method|struct)|add\s+(a\s+|an\s+)?(function|method|endpoint|field|test)|\w+\.(cs|csx))\b) file(Directory.Build.props)
  - content(c#)
  - content(csharp)
  - content(dotnet)
---

## Overview

Use when writing or reviewing C# on .NET: libraries, services, workers and their tests. Follow the project's target framework, analyzers and conventions.

## Mental model

The compiler checks declared contracts; runtime boundaries still validate real input. Every task, scope, disposable and database unit of work has one owner that awaits, cancels and disposes it. Your .NET knowledge is older than the installed SDK: read the project's versions first.

## Version gate

As of 2026-12: .NET 11 (11.0.0, released 2026-11-10, STS, C# 15) and .NET 10 (LTS, C# 14) are supported, both until 2028-11-14. .NET 8 and .NET 9 reached end of support on 2026-11-10.

- Read `global.json`, the target frameworks, `LangVersion`, `Nullable`, `Directory.Build.props`, `Directory.Packages.props` and the CI SDK before choosing syntax or APIs.
- A newer installed SDK does not authorize raising the target framework, language version or other settings.
- Don't set `LangVersion` to `latest` or `preview` to make code compile. The target framework selects the language version; a newer one is unsupported.

## What each version allows

Use a feature only when the project's lowest target reaches its line.

- C# 12, .NET 8: primary constructors, collection expressions, `TimeProvider`.
- C# 13, .NET 9: `params` spans and collections, `System.Threading.Lock` as a `lock` target, `Task.WhenEach`, `JsonSerializerOptions.Web`, built-in OpenAPI (`AddOpenApi`, `MapOpenApi`). `BinaryFormatter` always throws.
- C# 14, .NET 10: `extension` blocks, the `field` keyword in property accessors, null-conditional assignment, implicit span conversions, `LeftJoin` and `RightJoin`, LINQ for `IAsyncEnumerable<T>` in the framework (drop a direct `System.Linq.Async` reference). `dotnet new sln` writes `.slnx`. All of `BackgroundService.ExecuteAsync` runs on a background thread; work that must block startup goes in `StartAsync`.
- C# 15, .NET 11: `union` types and `closed` classes with exhaustive `switch`, collection expression arguments (`[with(capacity: n), ..items]`), extension indexers, labeled `break` and `continue`; `FullJoin` and tuple-returning joins, `Process.Run` and `Process.RunAndCaptureText`, async DataAnnotations validation, `Func<Task>` overloads of `ChangeToken.OnChange`. The memory-safety rules need `LangVersion` preview.
- .NET 11 behavior changes: `IHost.RunAsync` and `StopAsync` throw when a `BackgroundService` fails under `BackgroundServiceExceptionBehavior.StopHost`; scope disposal runs every disposer and throws `AggregateException` for several failures; unchecked floating-point conversions to small integer types saturate; nine `Microsoft.Extensions.*` packages moved into the shared framework, and an explicit reference warns NU1510.

Traps: a primary-constructor parameter is a captured parameter that can be reassigned, not a property; only records synthesize properties. `obj?.Property = value` skips the assignment and its right-hand side when `obj` is null, so don't use it where a null receiver is a bug. With C# 14, span overloads can bind inside expression trees and fail when the tree is interpreted.

## Types and contracts

- Nullable annotations are compile-time only. Validate public arguments and deserialized data at the boundary (`ArgumentNullException.ThrowIfNull`). Inside annotated code, don't null-check non-null types.
- Decide each member's intended nullability, then annotate. Don't silence a warning with `!`, `null!`, `default!`, or by changing `.` to `?.`, which skips the call instead of throwing. `= null!` is acceptable on a field the framework sets after construction. A method that can return null returns `T?`.
- `init` and record `with` are shallow: a referenced collection stays mutable. EF Core cannot update immutable entity types.
- `required` forces initialization, not validity. Check invariants in the constructor or factory.
- An enum can hold unnamed numeric values: reject unknown external values. On C# 15, model a fixed set of cases with `union` or `closed` so the compiler checks exhaustiveness.
- Use `DateTimeOffset` for timestamps in API types. Take `TimeProvider` instead of reading `DateTime.UtcNow`, so tests control time.
- Pass `StringComparison.Ordinal` or `OrdinalIgnoreCase` when comparing identifiers, keys and paths; overloads without it can be culture-sensitive.
- Follow the repository's `.editorconfig` for brace placement and namespace style (block or file-scoped); don't impose your own.
- Return request and response records from HTTP endpoints, not EF entities, which leak navigation properties.
- LINQ is deferred: materialize once instead of enumerating an `IEnumerable<T>` twice.

## Async and resource ownership

- Take `CancellationToken` as the last parameter and forward it to every callee that accepts one, including `IAsyncEnumerable` methods with `[EnumeratorCancellation]`. Catch `OperationCanceledException`, not `TaskCanceledException`, and don't report caller cancellation as a failure.
- Use `async void` only for event handlers: an exception there crashes the process. Give a callback API a `Func<Task>` overload; an async lambda passed as `Action` is `async void`.
- Write `async` and `await` instead of returning the inner `Task`: exceptions then surface on the task, and a later `using` stays correct.
- Create `TaskCompletionSource` with `TaskCreationOptions.RunContinuationsAsynchronously`. Otherwise continuations run inline on the setting thread.
- Dispose a `CancellationTokenSource` created for a timeout; until then its timer stays queued.
- Dispose streams and writers with `await using`, or call `FlushAsync` first: `Dispose` flushes buffered data synchronously.
- Don't wrap async I/O in `Task.Run`, and give work that blocks for the app's life a dedicated thread, not the thread pool.
- `Task.WhenAll` neither limits concurrency nor cancels siblings. Bound fan-out with `Parallel.ForEachAsync` and `MaxDegreeOfParallelism`, and decide what a partial failure means.
- Use `ConfigureAwait(false)` in general-purpose library code and leave it out of application code; ASP.NET Core has no synchronization context. Follow the repository.
- Await a `ValueTask` once and directly. Don't store it, await it twice or read its result early.

## Services and hosting

- A singleton must not capture a scoped service. Hosted services are singletons: create a scope per unit of work with `CreateAsyncScope`.
- The container disposes what it creates. Don't dispose injected services, don't register an `IDisposable` as transient, and keep `Dispose` from throwing.
- Chain `ValidateDataAnnotations().ValidateOnStart()` on options: without it, validation runs at first use. Don't replace missing configuration with silent defaults.
- Keep one long-lived `HttpClient` with `PooledConnectionLifetime` set, or take clients from `IHttpClientFactory`. `HttpClient` resolves DNS only when it opens a connection.
- Log with a constant message template and named placeholders, never interpolation or concatenation. Arguments are evaluated even when the level is off, so hot paths use `[LoggerMessage]` partial methods.
- Reuse one `JsonSerializerOptions` instance; a new one per call discards the serializer's metadata cache.

## Data access

- A `DbContext` is one unit of work and is not thread-safe. Await each call before the next; for parallel work create contexts from `IDbContextFactory`.
- For reads, project the needed columns with `Select` and use `AsNoTracking` when nothing will be saved. Stream large results with `AsAsyncEnumerable` instead of buffering them with `ToListAsync`.
- Use keyset pagination when users move page by page; `Skip` and `Take` are inefficient there.
- Two collection includes at the same level multiply rows: consider `AsSplitQuery`, which runs separate queries that can be inconsistent under concurrent writes. Lazy loading in a loop sends one query per row.
- Change many rows with `ExecuteUpdateAsync` or `ExecuteDeleteAsync` (EF Core 7 and later) instead of load, modify, save.
- Pass values to raw SQL through interpolated `FromSql`; never concatenate input into `FromSqlRaw`.
- Keep transactions and optimistic concurrency explicit. The in-memory provider does not verify SQL behavior; test queries against the production database engine.

## Failures

- Catch where recovery or translation is meaningful and rethrow with `throw;`. Outside the `catch` block use `ExceptionDispatchInfo.Capture(e).Throw()`.
- Log a failure once, with structured context, at the boundary that handles it (the endpoint or worker loop). Inner layers rethrow or translate without logging it again.
- Don't catch `Exception` to return a default, and don't turn canceled, unauthorized or failed work into an empty success.
- Retry only bounded, transient failures of operations that are safe to repeat.

## Build, packages and tests

- With central package management (`Directory.Packages.props`), add a `PackageVersion` there and a `PackageReference` without `Version` in the project.
- Check that a package ID exists and that its major version matches the target framework. Don't reference packages the framework already provides.
- Projects targeting .NET 10 or later audit transitive packages. For a warning on one, find the parent with `dotnet nuget why` and upgrade it; don't suppress the NU190x warnings wholesale.
- `dotnet test` arguments depend on the runner. VSTest takes `dotnet test <path> --filter "<expr>"`. Microsoft.Testing.Platform, selected by `"test": { "runner": "Microsoft.Testing.Platform" }` in `global.json`, takes `--project <path>` and framework flags such as xUnit v3 `--filter-method`. Confirm that the run executed tests.
- Add tests to existing test files with the existing framework and assertion library. Prefer one `[Theory]` with data over near-duplicate `[Fact]` methods. No Arrange, Act, Assert comments.

## Defaults of generated code to undo

Reviewers report these in generated .NET code. Do the opposite.

- Blocking with `.Result` or `.Wait()`, and discarding a task (`_ = SendAsync()`) so its exception is lost. Await it, or hand it to a hosted service.
- Writing a workaround for an API believed missing, or the previous release's pattern, such as a hand-built full outer join where `FullJoin` exists. Check the docs for the target version.
- Adding `Swashbuckle.AspNetCore` to a new .NET 9 or later project instead of the built-in OpenAPI support.
- Obsolete APIs: `WebClient`, `BinaryFormatter`, `RNGCryptoServiceProvider`. Use `HttpClient`, System.Text.Json and `RandomNumberGenerator`.
- Silencing trim, AOT or nullable warnings with `#pragma`, `NoWarn` or `!`. Fix the cause; for trimming, annotate with `DynamicallyAccessedMembers` or `RequiresUnreferencedCode`.
- Skipping or commenting out a failing test.
- Missing output encoding: in one study, 45% of generated C# samples failed security tests, and XSS defenses failed in 86% of relevant samples across four languages. Let Razor encode `@` values; never build HTML, script or SQL by concatenating untrusted input.

## Example

A worker that owns its loop, scope and time source. It needs C# 12 and .NET 8.

```csharp
public sealed partial class OutboxWorker(
    IServiceScopeFactory scopes, TimeProvider time, ILogger<OutboxWorker> logger)
    : BackgroundService
{
    protected override async Task ExecuteAsync(CancellationToken stoppingToken)
    {
        using var timer = new PeriodicTimer(TimeSpan.FromSeconds(30), time);
        while (await timer.WaitForNextTickAsync(stoppingToken))
        {
            // Hosted services are singletons: a scope per tick gives a fresh DbContext.
            await using var scope = scopes.CreateAsyncScope();
            var outbox = scope.ServiceProvider.GetRequiredService<IOutbox>();
            LogFlushed(logger, await outbox.FlushAsync(stoppingToken));
        }
    }

    [LoggerMessage(EventId = 1, Level = LogLevel.Information, Message = "Flushed {Count} messages")]
    private static partial void LogFlushed(ILogger logger, int count);
}
```

There is no `catch`: stopping cancels the wait, and any other exception reaches the host.

## Checklist

- [ ] Syntax, APIs and packages fit the project's SDK, language version and lowest target; no project setting was raised.
- [ ] Nullability is decided, not silenced; boundaries validate.
- [ ] Every task is awaited, every token forwarded, every scope and disposable owned.
- [ ] Queries project, page and stream in the database; no `DbContext` is shared across parallel work.
- [ ] Nothing from the generated-code list remains.
- [ ] Tests ran with a non-zero count, or the omitted checks are reported.

## References

- Versions: [.NET support policy](https://dotnet.microsoft.com/en-us/platform/support/policy/dotnet-core), [.NET 11](https://learn.microsoft.com/en-us/dotnet/core/whats-new/dotnet-11/overview), [.NET 11 breaking changes](https://learn.microsoft.com/en-us/dotnet/core/compatibility/11), [.NET 10 breaking changes](https://learn.microsoft.com/en-us/dotnet/core/compatibility/10.0), [C# 15](https://learn.microsoft.com/en-us/dotnet/csharp/whats-new/csharp-15), [C# 14](https://learn.microsoft.com/en-us/dotnet/csharp/whats-new/csharp-14), [C# 13](https://learn.microsoft.com/en-us/dotnet/csharp/whats-new/csharp-13), [language version](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/configure-language-version)
- Async: [David Fowler's async guidance](https://github.com/davidfowl/AspNetCoreDiagnosticScenarios/blob/master/AsyncGuidance.md), [ConfigureAwait FAQ](https://devblogs.microsoft.com/dotnet/configureawait-faq/)
- Contracts: [nullable reference types](https://learn.microsoft.com/en-us/dotnet/csharp/nullable-references), [records](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/builtin-types/record), [string comparison](https://learn.microsoft.com/en-us/dotnet/standard/base-types/best-practices-strings), [exceptions](https://learn.microsoft.com/en-us/dotnet/standard/exceptions/best-practices-for-exceptions)
- Services: [DI guidelines](https://learn.microsoft.com/en-us/dotnet/core/extensions/dependency-injection-guidelines), [options validation](https://learn.microsoft.com/en-us/dotnet/core/extensions/options), [HttpClient guidelines](https://learn.microsoft.com/en-us/dotnet/fundamentals/networking/http/httpclient-guidelines), [logging source generation](https://learn.microsoft.com/en-us/dotnet/core/extensions/logging/source-generation)
- Data: [EF Core efficient querying](https://learn.microsoft.com/en-us/ef/core/performance/efficient-querying), [DbContext lifetime](https://learn.microsoft.com/en-us/ef/core/dbcontext-configuration/)
- Coding agents: [dotnet/runtime agent instructions](https://github.com/dotnet/runtime/blob/main/.github/copilot-instructions.md), [dotnet/skills](https://github.com/dotnet/skills), [ASP.NET Core agent instructions](https://github.com/dotnet/aspnetcore/blob/main/.github/copilot-instructions.md), [EF Core agent instructions](https://github.com/dotnet/efcore/blob/main/.github/copilot-instructions.md), [Veracode GenAI report](https://www.veracode.com/blog/genai-code-security-report/)
