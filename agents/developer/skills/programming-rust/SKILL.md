---
name: programming-rust
title: "Rust Best Practices: Ownership, Errors, Async, Unsafe"
description: "Rust best practices: ownership and API design, errors and panics, async, unsafe, Cargo lints, testing and performance. Use when writing or reviewing Rust."
license: Apache-2.0
compatibility: "Requires cargo and rustc toolchain."
capabilities: programming-rust
rules:
  - match((?i)(^|\b(please|you|lets|let's|to|and|then)\s+)(implement|refactor)\w*\b|\b(compil(e|es|ed|er|ing|ation)|build\s+(error|fail\w*|break\w*)|panic\w*|stack\s*trace|traceback|segfault|unit\s+tests?|(fix|debug)\s+(the\s+|this\s+|a\s+)?(bug|build|crash|error|test|failure)s?|write\s+(a\s+|the\s+)?(function|test|module|class|method|struct)|add\s+(a\s+|an\s+)?(function|method|endpoint|field|test)|\w+\.(rs))\b) file(Cargo.toml)
  - content(rust)
---

## Overview

Write Rust where types carry the invariants, failures are values and each resource has one owner. As of 2026-12: stable Rust is 1.100.1 (2026-11-27) and the current edition is 2024. Read `rust-toolchain.toml` and the manifest's `edition`, `rust-version` (minimum supported Rust version, MSRV), features and `[lints]` before choosing syntax or dependencies. A newer compiler does not authorize raising the project's MSRV, changing its edition or changing project settings. Confirm an API's "Since" version in the docs before using it.

## Mental model

Borrow for temporary access; own data that must outlive the call; clone when independent ownership is the intent. A panic reports a bug; a `Result` reports a failure the program anticipates.

## Versions and editions

Use a feature only when the MSRV allows it. No `#![feature]` or nightly-only flag unless the project already builds on nightly. Minimum versions:

- 1.80 `LazyLock`, `LazyCell` (cover `lazy_static`, `once_cell`). 1.82 `&raw const`, `&raw mut` (replace `addr_of!`).
- 1.85 edition 2024; async closures `async || {}` with `AsyncFn` bounds. 1.86 trait-object upcasting, `get_disjoint_mut`. 1.88 let chains (`if let Some(x) = a && x > 0`, edition 2024 only). 1.89 `mismatched_lifetime_syntaxes` warns when a return type hides a lifetime: write `Iter<'_, T>`.
- 1.95 `cfg_select!` (covers `cfg-if`); `if let` guards in `match` (not counted for exhaustiveness). 1.96 `assert_matches!` (import it from `std`; not in the prelude); `Copy` ranges in `core::range`, so public functions take `impl RangeBounds`.
- 1.97 `CARGO_BUILD_WARNINGS=deny` in CI in place of `RUSTFLAGS=-Dwarnings`. 1.99 don't free memory from `Box::leak`; use `Box::into_raw` or `Box::into_non_null`.
- 1.100 the never type `!` is stable and its fallback is `!` in every edition: where inference relied on `()`, name the type (`f::<()>()?`). `Allocator` and `core::mem::DropGuard` (runs a closure on drop) are stable.

Edition 2024 changes behavior:

- `if let` scrutinee temporaries drop before `else` and tail-expression temporaries before locals, so a lock guard there is released earlier than in 2021.
- A returned `impl Trait` captures every in-scope lifetime; opt out with `+ use<>`.
- `extern` blocks, `no_mangle`, `export_name`, `link_section` and `std::env::set_var` need `unsafe`; `unsafe fn` bodies warn without `unsafe {}` blocks; references to `static mut` are denied (use an atomic, `Mutex` or `LazyLock`).
- Run `cargo fix --edition` as its own change and review it: it adds `unsafe` markers without checking them.
- It implies `resolver = "3"`, which prefers dependency versions compatible with `rust-version`; a virtual workspace (no root package) sets `resolver` itself.

## Ownership and API design

- Borrow (`&str`, `&[T]`, `&Path`) to read; take ownership when the function stores the value, not a borrow cloned inside.
- Replace `bool` and bare `Option` parameters with an enum or newtype. A newtype's constructor checks its invariant and returns an error; fields stay private.
- Implement `From`, `TryFrom`, `AsRef`; never `Into` or `TryInto`. Name conversions `as_` (free), `to_` (expensive), `into_` (consuming).
- Public types implement `Debug` and common traits, and stay `Send`.
- Breaking changes: a new public field on an all-public struct, a new enum variant, a trait item without a default, a tighter generic bound. Mark a public type that may grow `#[non_exhaustive]` when first published: outside the crate it blocks struct literals and `..base` updates and forces a wildcard arm. Seal a trait not meant for downstream impls with a private supertrait.
- Four or more optional inputs: a builder with infallible setters and a validating `build()`.
- Keep `Arc`, `Rc`, `Box`, `RefCell` out of public signatures unless the pointer is the API's purpose. One public path per item; no glob re-exports.
- A generic public function delegates to a non-generic inner function so the body compiles once.
- Destructors neither fail nor block; offer `close()` returning `Result`.

## Errors and panics

- Panic only for a broken invariant or a violated precondition. Don't return a detected bug as `Err`, and don't turn failed parsing, I/O or configuration into a default value unless the contract documents it.
- Prefer `expect` with the invariant as the message, phrased with "should" (`expect("regex literal should compile")`). External input is never an invariant.
- Library errors implement `std::error::Error`, are `Send + Sync + 'static`, never `()`, with lowercase `Display` text and no trailing punctuation. Keep `anyhow::Error` out of a library's public API.
- An application uses one application-level error crate (for example `anyhow`) and adds context where the operation is known.
- Keep the cause reachable through `Error::source`; avoid `map_err(|_| ...)`, which discards it. Context carries no secrets. Log once, where the failure is handled.

## Async and concurrency

Cancelling a future means dropping it: `select!` drops losing branches, `timeout` drops its future on expiry, `try_join!` drops the rest on the first error.

- Cancel-safe (dropping loses nothing): `recv`, `accept`, `read`, `write`. Not: `read_exact`, `read_to_end`, `write_all` (lose data); `Mutex::lock`, `Semaphore::acquire` (lose the queue position).
- A cancelled `tx.send(v)` drops `v`: reserve a permit first.
- In a `select!` loop, create a long-running future once before the loop, pin it and poll `&mut fut`.
- Don't `.await` in a `select!` handler while another branch polls a `&mut` future holding a resource the handler needs: that future is not polled, so the task deadlocks. Spawn it instead.
- Work that must survive the caller's cancellation runs in a spawned task. Restore invariants broken across an `.await` in a `Drop` guard.
- Wrap a `std::sync::Mutex` in a struct with non-async methods so the guard cannot cross an `.await`. Use `tokio::sync::Mutex` only when the lock must be held across one.
- Stay under 10 to 100 microseconds between `.await` points. Blocking I/O goes to `spawn_blocking`, CPU-bound work to `rayon`, an endless loop to its own thread. `spawn_blocking` tasks cannot be aborted; runtime shutdown waits for them.
- Dropping a `JoinHandle` detaches the task; dropping a `JoinSet` aborts its tasks. Shut down by signalling a `CancellationToken`, then waiting on a `TaskTracker` or `JoinSet`.
- Bound channels and task concurrency. Avoid cycles of bounded channels: they deadlock when full.
- `tokio::spawn` needs a `Send` future: drop non-`Send` values such as `Rc` in an inner block before the next `.await`.
- `async fn` in a trait (1.75+) is not dyn-compatible and promises no `Send` future. In a public trait write `fn f(&self) -> impl Future<Output = T> + Send` or use `trait_variant`.

## Unsafe

- Use `unsafe` only with a stated reason; prefer a safe interface. Put caller or implementer obligations under `# Safety` and use `// SAFETY:` to explain why the particular operation or impl meets its contract here.
- When writing or reviewing unsafe code or changing a safe path that maintains its invariants, use [the unsafe boundary checklist](reference/unsafe-boundary-review.md) to trace the contract to the code that enforces it.
- Soundness depends on every function that can touch the same private fields: keep them private to one module and review the module, not the block.
- Run tests under `cargo +nightly miri test`. Miri detects undefined behavior only in the executions it runs, so cover each unsafe path at its boundary inputs and add `-Zmiri-many-seeds` for concurrent code.

## Cargo and lints

- Workspace: versions once in `[workspace.dependencies]`, inherited with `name.workspace = true`; lints in `[workspace.lints]`, with `[lints] workspace = true` in every member.
- Give a lint group `priority = -1` so single lints override it: `pedantic = { level = "warn", priority = -1 }`. Cherry-pick from `clippy::restriction` and `nursery`; never enable them whole. Picks: `undocumented_unsafe_blocks`, `allow_attributes_without_reason`, `map_err_ignore`, rustc's `missing_debug_implementations`. Keep items private until another module needs them; `unreachable_pub` flags `pub` items no other crate can reach.
- Prefer `#[expect(lint, reason = "...")]` (1.81+) over `#[allow]`: it warns once the suppression is stale.
- Features are additive. Use a `std` feature, never `no_std`; avoid mutually exclusive features, because Cargo builds a dependency with the union of requested features. Check combinations with `cargo hack`.
- Verify the MSRV with `cargo hack check --rust-version --workspace --all-targets --ignore-private`.
- Commit `Cargo.lock` when in doubt, libraries included; it does not bind consumers, so CI also tests after `cargo update`.
- `[profile]` is read only from the workspace root.

## Testing

- Unit tests sit in `#[cfg(test)] mod tests` beside the code; `tests/` sees only the public API. Each file directly under `tests/` is a separate crate that links the library again: use one binary (`tests/it/main.rs` with submodules).
- Route tests through one `check(input, expected)` helper. Write expected values by hand; recomputing them with the code's own logic proves nothing.
- Doc examples use `?` inside a hidden `# fn main() -> Result<...>` wrapper. `cargo nextest` skips doctests: also run `cargo test --doc`.
- Where already in use: `proptest` complements hand-picked cases (commit `proptest-regressions`); `insta` snapshots fit large or often-changing output.

## Performance

- Profile a release build first; only hot code is worth changing.
- Allocation: `with_capacity` for a known size; `clear()` and reuse a buffer across iterations; `read_line` into one `String` instead of `lines()`; return `impl Iterator` instead of a `Vec` that is only iterated again.
- Bounds checks: iterate instead of indexing, or slice once before the loop.
- `#[inline]` matters for small non-generic functions called across crates; generic functions are already inlinable.
- Build time: `cargo build --timings` finds slow crates; `cargo llvm-lines` finds monomorphization bloat.

## Generated-code defaults to undo

- Remove unneeded `return`, `Box` around locals or `Vec`, redundant casts, and `unsafe` where safe code works.
- When porting from C#, Java or C++, don't copy constructs one for one. After moving an item, leave no re-export at its old path.
- Doc comments describe the code as it is, not how the change was designed.
- Confirm a crate exists before adding it.

## Example

Reserving capacity first keeps the message with the caller when the timeout wins:

```rust
use std::time::Duration;
use tokio::{sync::mpsc, time::timeout};

async fn send_or_keep<T>(tx: &mpsc::Sender<T>, msg: T, limit: Duration) -> Result<(), T> {
    match timeout(limit, tx.reserve()).await {
        Ok(Ok(permit)) => {
            permit.send(msg);
            Ok(())
        }
        // Timed out or receiver closed: the caller still owns `msg`.
        _ => Err(msg),
    }
}
```

## Checklist

- [ ] Syntax, std APIs, dependencies and features fit the declared MSRV and edition.
- [ ] Each `.await` checked for cancellation; no blocking call or std lock guard across it; tasks and channels bounded.
- [ ] Each affected unsafe operation or impl has a local justification; affected safe paths preserve its invariants. Cover executable paths with focused Miri tests where supported.
- [ ] No swallowed failure or tautological test.
- [ ] Use project formatting, Clippy and focused tests when execution is authorized; cover failure paths and supported feature combinations. Report checks skipped.

## References

- Releases: [index](https://blog.rust-lang.org/releases/), [1.100.1](https://blog.rust-lang.org/2026/11/27/Rust-1.100.1/), [1.100.0](https://blog.rust-lang.org/2026/11/12/Rust-1.100.0/), [1.99](https://blog.rust-lang.org/2026/10/01/Rust-1.99.0/), [1.97](https://blog.rust-lang.org/2026/07/09/Rust-1.97.0/), [1.96](https://blog.rust-lang.org/2026/05/28/Rust-1.96.0/), [1.95](https://blog.rust-lang.org/2026/04/16/Rust-1.95.0/), [1.89](https://blog.rust-lang.org/2025/08/07/Rust-1.89.0/), [1.88](https://blog.rust-lang.org/2025/06/26/Rust-1.88.0/), [1.86](https://blog.rust-lang.org/2025/04/03/Rust-1.86.0/), [1.85](https://blog.rust-lang.org/2025/02/20/Rust-1.85.0/), [1.82](https://blog.rust-lang.org/2024/10/17/Rust-1.82.0/), [1.81](https://blog.rust-lang.org/2024/09/05/Rust-1.81.0/), [1.80](https://blog.rust-lang.org/2024/07/25/Rust-1.80.0/), [1.75](https://blog.rust-lang.org/2023/12/21/async-fn-rpit-in-traits/).
- [Edition 2024](https://doc.rust-lang.org/edition-guide/rust-2024/index.html). Cargo: [resolver](https://doc.rust-lang.org/cargo/reference/resolver.html), [features](https://doc.rust-lang.org/cargo/reference/features.html), [workspaces](https://doc.rust-lang.org/cargo/reference/workspaces.html), [lints](https://doc.rust-lang.org/cargo/reference/manifest.html), [profiles](https://doc.rust-lang.org/cargo/reference/profiles.html), [semver](https://doc.rust-lang.org/cargo/reference/semver.html), [CI](https://doc.rust-lang.org/cargo/guide/continuous-integration.html), [lockfile](https://doc.rust-lang.org/cargo/guide/cargo-toml-vs-cargo-lock.html).
- API and errors: [API guidelines](https://rust-lang.github.io/api-guidelines/checklist.html), [Microsoft guidelines](https://microsoft.github.io/rust-guidelines/agents/all.txt), [std::error](https://doc.rust-lang.org/std/error/index.html), [unwrap](https://burntsushi.net/unwrap/), [non_exhaustive](https://doc.rust-lang.org/reference/attributes/type_system.html), [rust-analyzer style](https://rust-analyzer.github.io/book/contributing/style.html).
- Async: [select!](https://docs.rs/tokio/latest/tokio/macro.select.html), [shared state](https://tokio.rs/tokio/tutorial/shared-state), [shutdown](https://tokio.rs/tokio/topics/shutdown), [spawn_blocking](https://docs.rs/tokio/latest/tokio/task/fn.spawn_blocking.html), [blocking](https://ryhl.io/blog/async-what-is-blocking/), [actors](https://ryhl.io/blog/actors-with-tokio/), [cancel safety](https://rfd.shared.oxide.computer/rfd/400), [futurelock](https://rfd.shared.oxide.computer/rfd/0609), [cancellation](https://sunshowers.io/posts/cancelling-async-rust/).
- Unsafe and lints: [Rustonomicon](https://doc.rust-lang.org/nomicon/working-with-unsafe.html), [safety comments](https://std-dev-guide.rust-lang.org/policy/safety-comments.html), [Miri](https://github.com/rust-lang/miri), [Clippy groups](https://doc.rust-lang.org/clippy/lints.html), [lint attributes](https://doc.rust-lang.org/reference/attributes/diagnostics.html).
- Testing and performance: [test organization](https://doc.rust-lang.org/book/ch11-03-test-organization.html), [integration tests](https://matklad.github.io/2021/02/27/delete-cargo-integration-tests.html), [how to test](https://matklad.github.io/2021/05/31/how-to-test.html), [nextest](https://nexte.st/), [Performance Book](https://nnethercote.github.io/perf-book/heap-allocations.html), [inline](https://matklad.github.io/2021/07/09/inline-in-rust.html).
- Generated code: [RustEvo](https://arxiv.org/abs/2503.16922), [translation study](https://arxiv.org/html/2405.11514), [AI guidelines](https://microsoft.github.io/rust-guidelines/guidelines/ai/index.html), [rustc conventions](https://rustc-dev-guide.rust-lang.org/conventions.html), [crate hallucination](https://arxiv.org/abs/2606.08444).
