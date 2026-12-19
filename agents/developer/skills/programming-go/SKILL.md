---
name: programming-go
title: "Go Best Practices: Packages, Errors and Concurrency"
description: "Go (Golang) best practices: packages and interfaces, errors, concurrency and lifecycle, HTTP, files and tests. Use when writing or reviewing Go code."
license: Apache-2.0
compatibility: "Requires the Go toolchain selected by the project."
rules:
  - match((?i)(^|\b(please|you|lets|let's|to|and|then)\s+)(implement|refactor)\w*\b|\b(compil(e|es|ed|er|ing|ation)|build\s+(error|fail\w*|break\w*)|panic\w*|stack\s*trace|traceback|segfault|unit\s+tests?|(fix|debug)\s+(the\s+|this\s+|a\s+)?(bug|build|crash|error|test|failure)s?|write\s+(a\s+|the\s+)?(function|test|module|class|method|struct)|add\s+(a\s+|an\s+)?(function|method|endpoint|field|test)|\w+\.(go))\b) file(go.mod)
  - content(golang)
---

## Overview

Write Go a reviewer can verify by reading: small packages, concrete types, inspectable errors, goroutines with an owner. As of 2026-12: Go 1.27 is the current stable release (1.27.4, released 2026-11-10) and 1.26 is the other supported line (1.26.11). Go 1.28 is a draft expected in February 2027; do not write for it.

The `go` line in `go.mod` or `go.work` is the contract: it is the module's minimum Go version, the compiler rejects language features newer than it, and it selects runtime defaults. A newer installed toolchain does not authorize raising it, adding a `toolchain` line, or changing build tags, `GODEBUG` settings or CI. Change those only when the task asks for an upgrade; read them before using the version table.

## Mental model

- Use the least mechanism: a core language construct, then the standard library, then a dependency the module already has, then a new one.
- Keep control flow and ownership visible. Prefer plain functions, structs and wiring in `main` to interfaces, generics, goroutines, `init` functions and mutable package-level variables.
- Write synchronous functions: they return their result and finish their goroutines first. The caller adds concurrency.
- Abstract for a use that exists, not one you expect.

## Version gates

Use a row only when the module's `go` line is at or above it.

| Go | Available from this version |
|---|---|
| 1.21 | Built-ins `min`, `max`, `clear`. Packages `slices`, `maps`, `cmp`, `log/slog`. `sync.OnceValue`. `context.WithoutCancel`. |
| 1.22 | Each loop iteration gets new variables: drop `x := x`. `for i := range n`. `ServeMux` patterns with a method and wildcards (`"GET /items/{id}"`, read with `r.PathValue("id")`). `math/rand/v2`. |
| 1.23 | Range-over-function iterators and `iter`; `slices.Collect`, `slices.Sorted(maps.Keys(m))`. Unreferenced timers and tickers are collected without `Stop`, and timer channels are unbuffered: `time.After` in a loop is fine and `Reset` needs no drain. |
| 1.24 | `tool` directives in `go.mod` replace `tools.go`. `for b.Loop()` in benchmarks. `t.Context()`. `os.Root` confines file access to a directory. JSON `omitzero`. `strings.SplitSeq`. `runtime.AddCleanup` instead of `SetFinalizer`. `crypto/rand.Read` never returns an error. |
| 1.25 | `sync.WaitGroup.Go`. `testing/synctest` (`synctest.Test`, `synctest.Wait`). `GOMAXPROCS` follows the cgroup CPU limit on Linux; setting it by hand turns that off. `http.CrossOriginProtection`. vet adds `waitgroup` and `hostport` (build addresses with `net.JoinHostPort`). |
| 1.26 | `new(expr)` for optional pointer fields. `errors.AsType[E](err)`. `go fix` rewrites older idioms and applies `//go:fix inline`. `ReverseProxy.Director` is deprecated: use `Rewrite`. |
| 1.27 | Methods may declare type parameters; interface methods may not, and a generic method cannot implement an interface method. `encoding/json/v2` and `encoding/json/jsontext` are available; `encoding/json` keeps its behavior on the v2 engine, but error text may differ (`GOEXPERIMENT=nojsonv2` opts out for now). New `uuid` package. `goroutineleak` profile in `runtime/pprof`. `go test` runs the `stdversion` check; vet reports `%w` applied to a `*E` when `E` implements `error`. HTTP/1 response bodies drain on `Close`. `gofmt` realigns a few files: keep that out of feature diffs. |

- Not stable: `simd`, `simd/archsimd` (behind `GOEXPERIMENT=simd`), `runtime/secret`.
- Calling `encoding/json/v2` directly changes wire behavior (duplicate names and invalid UTF-8 rejected, case-sensitive field matching): test stored payloads first.
- To update idioms, preview with `go fix -diff ./...` on a clean tree, keep the result as its own change, and run it twice: one fix can enable another.

## Defaults of generated code to replace

The Go team reports that coding assistants write older idioms even when a newer form exists. Write the newer form when the `go` line allows it:

- `any`, not `interface{}`. `strings.Cut` and `strings.CutPrefix`, not index arithmetic or `HasPrefix` plus `TrimPrefix`. `min` and `max`, not `if` clamps. `for range n`, not a three-clause counting loop.
- `slices.Contains`, `slices.Sort` for ordered types and the `maps` functions, not hand-written loops or `sort.Slice`. Exception: `slices.Clone` of a nil slice returns nil, unlike `append([]T{}, s...)`, which returns an empty non-nil slice.
- `wg.Go(f)`, not `wg.Add(1)` with `defer wg.Done()`. `errors.AsType`, not a declared target and `errors.As`. `atomic.Int64` and the other atomic types, not `sync/atomic` functions on a plain integer.
- `omitzero`, not `omitempty`, on `time.Time` and struct fields.
- In tests: `for b.Loop()`, not a loop over `b.N`; `t.Context()`, not `context.WithCancel(context.Background())`.
- Do not test a slice or map for nil or length before ranging over it or reading a key: `range`, `len` and a map read are defined for nil.
- No deprecated APIs: `io/ioutil` (use `io` and `os`), `rand.Seed` (the generator seeds itself since 1.20), `ReverseProxy.Director`.

## Packages, types and interfaces

- Define an interface in the consuming package, with only the methods it calls. The implementing package returns concrete types, with no interface for mocking.
- Use a type parameter when the same code works for every type; when it only calls methods, take an interface.
- For many optional inputs, pass an option struct as the last parameter. Variadic option functions need much more code; use them only when it pays off, as when most calls pass none. Never put a context in an option struct.
- A function that can fail returns `error`, never a concrete error pointer type: a nil pointer stored in an `error` is not nil. Return a literal `nil` on success.
- Avoid embedding types in exported structs unless the embedding gives a tangible benefit: the embedded methods become your API, and removing them breaks callers.
- Copy a slice or map before storing an argument or returning state.
- Hold a `sync.Mutex` by value, give its type pointer receivers, never copy the type.
- Use `time.Duration` and `time.Time` in signatures, not integers.
- Start an enum at `iota + 1`, or name the zero value as unknown, unless zero is the wanted default: an unset field must not read as a real choice.
- Use `netip.Addr` in new code, not `net.IP`: it is immutable, comparable and usable as a map key.
- Name a package for what it provides, not `util` or `common`. An `internal/` package is importable only from the tree rooted at the parent of `internal`.
- `sync.Pool` has no type parameter: store pointers.

## Errors

- Wrapping with `%w` makes the wrapped error part of your API. Wrap when callers should match the cause; use `%v` to hide an implementation detail and at system boundaries such as RPC and storage.
- Put `%w` at the end: `fmt.Errorf("load config: %w", err)`. Add only what the cause lacks; `os` errors already carry the path. Leave out "failed to": it repeats at every level.
- Handle an error once: return or log it, not both. Only `main` calls `os.Exit` or `log.Fatal`.
- Report a missing result with an `ok` or `error` return, not a special value such as -1.
- Export an error value or type only for a caller decision.
- Check `Close` errors on files you wrote.

## Concurrency and lifecycle

- Before writing `go`, decide who waits for the goroutine, what stops it, and where its error goes.
- Start goroutines for concurrent work and let them exit when done. Bound work in flight with `errgroup.SetLimit` or a semaphore channel; a pool of long-lived workers leaves idle goroutines behind.
- `wg.Add` runs before the `go` statement, never inside the goroutine. The function passed to `wg.Go` must not panic.
- Make channels usually unbuffered or size 1; a larger buffer needs a stated reason. The sending side closes a channel after its last send; with several senders, one coordinator closes it after all of them finish.
- `errgroup.WithContext` stops only the workers that watch its context.
- Pass `context.Context` as the first parameter and do not store it in a struct. Always call the cancel function. Pass the request context through network and database calls. Use your own type for context keys, not a string, and `context.WithoutCancel` for work that must outlive the request.
- Test time-dependent code in `synctest.Test`, not with real sleeps. `go test -race` reports only races that execute, so cover shutdown and error paths.

## HTTP, files and data

- A zero `http.Server`, `http.ListenAndServe`, `http.Get` and `http.DefaultClient` have no timeouts: set `ReadHeaderTimeout`, `IdleTimeout` and, unless handlers stream, `WriteTimeout` on a server and `Timeout` on a client. Register handlers on your own `ServeMux`; any imported package can add routes to `http.DefaultServeMux`.
- Reuse clients and transports. Close every response body; also read it to EOF below Go 1.27 or when it may be large: Close drains only up to a limit. Limit request bodies with `http.MaxBytesReader`.
- Open outside-supplied paths through `os.Root`; `filepath.Join` plus a check is open to `..` segments, symlinks and check-then-use races. Below Go 1.24, validate with `filepath.IsLocal`.
- Generate keys and secrets with `crypto/rand`, not `math/rand` or `math/rand/v2`.
- Log with `log/slog`: key-value attributes, `LogAttrs` on hot paths.
- Put per-item cleanup in a helper, not a `defer` inside a loop.

## Tests

- Add a case as one table row; add a test with every bug fix.
- Failure messages name the function and inputs, got before want. Use `t.Errorf` so the test keeps going; `t.Fatalf` is for failed setup, on the test's own goroutine only.
- Compare structures with `cmp.Diff` where the module has go-cmp, not `reflect.DeepEqual`. Avoid introducing an assertion library.
- Test HTTP and RPC integrations over the real transport against a test server.

## Example

Bounded fan-out behind a synchronous signature. `errgroup` is in `golang.org/x/sync`; without it, use a `sync.WaitGroup` and a semaphore channel.

```go
// fetchAll returns bodies in input order; no goroutine outlives the call.
func fetchAll(ctx context.Context, urls []string, limit int,
	fetch func(context.Context, string) ([]byte, error)) ([][]byte, error) {
	g, ctx := errgroup.WithContext(ctx)
	g.SetLimit(limit) // g.Go blocks at the limit
	out := make([][]byte, len(urls))
	for i, u := range urls { // per-iteration variables: go 1.22
		g.Go(func() error {
			body, err := fetch(ctx, u)
			if err != nil {
				return fmt.Errorf("fetch %q: %w", u, err)
			}
			out[i] = body // one writer per index: no mutex
			return nil
		})
	}
	if err := g.Wait(); err != nil {
		return nil, err
	}
	return out, nil
}
```

## Checklist

- [ ] The `go` line allows every feature and symbol used; `go.mod`, build tags and CI are unchanged unless the task asked.
- [ ] No older idiom or deprecated API where a replacement is available.
- [ ] Each `%w` exposes its cause on purpose; each error is handled once; success returns a literal `nil`.
- [ ] Every goroutine has a waiter, a stop signal and a bound. Servers and clients have timeouts.
- [ ] When allowed to run commands: `gofmt`, `go vet ./...`, focused tests, `go test -race`. Report skips.

## References

- Versions: [releases](https://go.dev/doc/devel/release), [1.27](https://go.dev/doc/go1.27), [1.26](https://go.dev/doc/go1.26), [1.25](https://go.dev/doc/go1.25), [1.24](https://go.dev/doc/go1.24), [1.23](https://go.dev/doc/go1.23), [1.22](https://go.dev/doc/go1.22), [1.21](https://go.dev/doc/go1.21), [1.20](https://go.dev/doc/go1.20), [1.28 draft](https://go.dev/doc/go1.28), [go.mod](https://go.dev/doc/modules/gomod-ref).
- Tooling: [go fix](https://go.dev/blog/gofix), [its analyzers](https://pkg.go.dev/golang.org/x/tools/go/analysis/passes/modernize), [staticcheck](https://staticcheck.dev/docs/checks/), [race detector](https://go.dev/doc/articles/race_detector).
- Style: [Code Review Comments](https://go.dev/wiki/CodeReviewComments), Google [guide](https://google.github.io/styleguide/go/guide), [decisions](https://google.github.io/styleguide/go/decisions), [best practices](https://google.github.io/styleguide/go/best-practices), [Uber guide](https://github.com/uber-go/guide/blob/master/style.md), [Practical Go](https://dave.cheney.net/practical-go/presentations/qcon-china.html), [FAQ](https://go.dev/doc/faq).
- Errors, types, context: [Errors in Go 1.13](https://go.dev/blog/go1.13-errors), [errors](https://pkg.go.dev/errors), [When To Use Generics](https://go.dev/blog/when-generics), [Contexts and structs](https://go.dev/blog/context-and-structs), [context](https://pkg.go.dev/context).
- Concurrency, tests: [Rethinking Classical Concurrency Patterns](https://drive.google.com/file/d/1nPdvhB0PutEJzdCq5ms6UI58dp50fcAN/view), [errgroup](https://pkg.go.dev/golang.org/x/sync/errgroup), [sync](https://pkg.go.dev/sync), [time](https://pkg.go.dev/time), [synctest](https://pkg.go.dev/testing/synctest), [Go Testing By Example](https://research.swtch.com/testing).
- HTTP, files, data: [Exposing Go on the Internet](https://blog.cloudflare.com/exposing-go-on-the-internet/), [net/http timeouts](https://blog.cloudflare.com/the-complete-guide-to-golang-net-http-timeouts/), [net/http](https://pkg.go.dev/net/http), [os.Root](https://go.dev/blog/osroot), [netip](https://pkg.go.dev/net/netip), [netaddr](https://tailscale.com/blog/netaddr-new-ip-type-for-go), [slog](https://pkg.go.dev/log/slog), [JSON v2](https://pkg.go.dev/encoding/json/v2).
