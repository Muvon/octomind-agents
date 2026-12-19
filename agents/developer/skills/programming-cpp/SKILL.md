---
name: programming-cpp
title: "C++ Best Practices: Lifetime, Errors and Concurrency"
description: "C++ best practices by language standard: ownership and lifetime, types, errors, concurrency, build diagnostics. Use when writing or reviewing C++."
license: Apache-2.0
compatibility: "Requires the project's C++ compiler, standard library, and build system."
rules:
  - match((?i)(^|\b(please|you|lets|let's|to|and|then)\s+)(implement|refactor)\w*\b|\b(compil(e|es|ed|er|ing|ation)|build\s+(error|fail\w*|break\w*)|panic\w*|stack\s*trace|traceback|segfault|unit\s+tests?|(fix|debug)\s+(the\s+|this\s+|a\s+)?(bug|build|crash|error|test|failure)s?|write\s+(a\s+|the\s+)?(function|test|module|class|method|struct)|add\s+(a\s+|an\s+)?(function|method|endpoint|field|test)|\w+\.(cpp|cc|cxx|hpp|hh))\b) file(CMakeLists.txt)
  - match((?i)(^|\b(please|you|lets|let's|to|and|then)\s+)(implement|refactor)\w*\b|\b(compil(e|es|ed|er|ing|ation)|build\s+(error|fail\w*|break\w*)|panic\w*|stack\s*trace|traceback|segfault|unit\s+tests?|(fix|debug)\s+(the\s+|this\s+|a\s+)?(bug|build|crash|error|test|failure)s?|write\s+(a\s+|the\s+)?(function|test|module|class|method|struct)|add\s+(a\s+|an\s+)?(function|method|endpoint|field|test)|\w+\.(cpp|cc|cxx|hpp|hh))\b) file(meson.build)
  - match((?i)(^|\b(please|you|lets|let's|to|and|then)\s+)(implement|refactor)\w*\b|\b(compil(e|es|ed|er|ing|ation)|build\s+(error|fail\w*|break\w*)|panic\w*|stack\s*trace|traceback|segfault|unit\s+tests?|(fix|debug)\s+(the\s+|this\s+|a\s+)?(bug|build|crash|error|test|failure)s?|write\s+(a\s+|the\s+)?(function|test|module|class|method|struct)|add\s+(a\s+|an\s+)?(function|method|endpoint|field|test)|\w+\.(cpp|cc|cxx|hpp|hh))\b) file(conanfile.txt)
  - match((?i)(^|\b(please|you|lets|let's|to|and|then)\s+)(implement|refactor)\w*\b|\b(compil(e|es|ed|er|ing|ation)|build\s+(error|fail\w*|break\w*)|panic\w*|stack\s*trace|traceback|segfault|unit\s+tests?|(fix|debug)\s+(the\s+|this\s+|a\s+)?(bug|build|crash|error|test|failure)s?|write\s+(a\s+|the\s+)?(function|test|module|class|method|struct)|add\s+(a\s+|an\s+)?(function|method|endpoint|field|test)|\w+\.(cpp|cc|cxx|hpp|hh))\b) file(conanfile.py)
  - match((?i)(^|\b(please|you|lets|let's|to|and|then)\s+)(implement|refactor)\w*\b|\b(compil(e|es|ed|er|ing|ation)|build\s+(error|fail\w*|break\w*)|panic\w*|stack\s*trace|traceback|segfault|unit\s+tests?|(fix|debug)\s+(the\s+|this\s+|a\s+)?(bug|build|crash|error|test|failure)s?|write\s+(a\s+|the\s+)?(function|test|module|class|method|struct)|add\s+(a\s+|an\s+)?(function|method|endpoint|field|test)|\w+\.(cpp|cc|cxx|hpp|hh))\b) file(vcpkg.json)
  - content(c++)
  - content(cpp)
---

## Overview

Write C++ with value semantics, scope-bound cleanup, and stated lifetime contracts, at the language level the project already targets. As of 2026-12: C++23 (ISO/IEC 14882:2024) is the published standard. C++26 failed its first ISO approval ballot over contracts; WG21 finished the technical work again in November 2026; a second ballot is pending, so C++26 is not published. Current releases: GCC 16.2, Clang and libc++ 23.1, MSVC Build Tools 14.52 (Visual Studio 2026 18.12), CMake 4.5.

Read build presets, compiler versions, the selected standard, the standard-library implementation, and CI targets first. A newer local toolchain does not authorize raising the project's minimum standard or compiler version, or changing warning, hardening, or dependency settings; propose such a change separately. A compiler that accepts `-std=c++23` does not prove a library facility exists: check the vendor status page or a feature-test macro such as `__cpp_lib_expected`.

## Mental model

Every resource has one owner; every view has a lifetime that someone must prove. RAII (resource acquisition is initialization) makes cleanup follow scope exit, exceptions included. It does not prevent dangling views or unsynchronized shared mutation. Those need a contract a reviewer can check: who owns, who borrows, for how long, on which thread.

## What each standard allows

Use a row only when the selected standard and every supported compiler and library reach it. Don't add a migration or compatibility wrapper just for newer syntax.

| Standard | Facilities | Support |
|----------|------------|-----------------------|
| C++20 | Concepts, ranges, `std::span`, `std::format`, `std::jthread` with stop tokens, `consteval`, `constinit`, `std::ssize`. | GCC 16 defaults to `-std=gnu++20`, and its C++20 library is no longer experimental (ABI differs from C++20 code built by older GCC). Clang's documented default is `gnu++17`. GCC modules are experimental behind `-fmodules`. |
| C++23 | `std::expected`, `std::print`, `std::ranges::to`, explicit object parameters, `std::mdspan`, `std::flat_map`, `std::move_only_function`, `import std`. | `/std:c++23` exists from MSVC 14.52; older toolsets have only `/std:c++23preview`, now a deprecated alias. Explicit object parameters need GCC 14 or Clang 18. libstdc++ 16 still labels its C++23 and C++26 library support experimental. |
| C++26, unpublished | Pack indexing, `= delete("reason")`, reflection, contracts (`pre`, `post`, `contract_assert`), erroneous behavior for uninitialized reads, hardened library preconditions, `std::inplace_vector`, `std::function_ref`, `std::optional<T&>`. | GCC 16 implements reflection (`-std=c++26 -freflection`), contracts, and erroneous behavior; Clang 23 implements none of the three. Trivial relocation (P2786) was removed from C++26. |

## Ownership and lifetime

- Let RAII members implement cleanup, copy, and move: the rule of zero. A type that owns a resource directly defines or deletes all five special members and marks its move operations `noexcept`; otherwise standard containers may copy instead of move.
- Don't give a copyable or movable class `const` or reference data members: they remove assignment and turn a move of that member into a copy. Keep it private, without a setter.
- Use `unique_ptr` for exclusive ownership and `shared_ptr` only for shared lifetime, with `weak_ptr` to break cycles. Shared ownership does not synchronize the pointee. A function that only uses an object takes `T&` or `T*`; it takes a smart pointer only to share or transfer ownership.
- Raw pointers, references, `string_view`, and `span` borrow. Don't keep or return them past their backing storage. Container reallocation and mutation invalidate them, and lazy ranges hold references to their source and predicates.
- Pass `string_view` by value. It is not NUL-terminated, so don't hand its `data()` to an API that expects a terminator. When a view is stored in a member or container, write down why the buffer outlives it, or store the owning type.
- A temporary in a range-`for` initializer, as in `for (auto& x : make().items())`, lives through the loop only in C++23 mode, from GCC 15 and Clang 20. Below that, name the temporary first.
- A lambda that is returned, stored, or run on another thread captures by value or by move. A coroutine takes its parameters by value, is not a capturing lambda, and holds no lock across a suspension point: reference parameters and captures can be destroyed at the first suspension.
- Return locals by name: `return std::move(local)` blocks return value optimization. `std::move` of a `const` object, or into a `const&` parameter, compiles and copies.
- For an optional input, take `const T*` or add an overload. `const std::optional<T>&` copies a `T` argument into a temporary.
- Loop over a map with `const auto&` or structured bindings. `const std::pair<K, V>&` copies every element, because the element type is `std::pair<const K, V>`.
- Prefer `push_back` to `emplace_back` when both accept the argument. `emplace_back` also calls explicit constructors, so a wrong argument can compile.
- A moved-from standard object is valid but unspecified; check an operation's preconditions before reuse. A custom type defines its own valid moved-from state and documents it; don't leave it to a bare `= default` move.
- A base deleted through a base pointer needs a public virtual destructor; otherwise make it protected and nonvirtual.
- Don't define namespace-scope objects with nontrivial destructors, and review any with dynamic initialization (initialization order). Use `constexpr` or `constinit` data, or a function-local static: its initialization is thread-safe, so don't hand-write double-checked locking.

## Types, errors, and numeric correctness

- Use `optional` for expected absence, `variant` for closed alternatives, and `expected<T, E>` for recoverable failure where it fits the project's error model. Don't replace established exceptions globally.
- Some codebases ban exceptions, RTTI, or library parts (Chromium bans `std::function`, `std::shared_ptr`, and `<regex>`). Find the project's rule before using them.
- Check an `expected` or `optional` before `operator*`. Unchecked access is undefined behavior, and a hardened C++26 library makes it a contract violation, not an error value. Don't turn failed parsing, I/O, or configuration into an empty object or zero.
- Mark results `[[nodiscard]]` when discarding them breaks the contract. Keep destructors nonthrowing; offer an explicit operation when callers must see a finalization error.
- Initialize values, validate narrowing conversions, and check arithmetic that can overflow. Signed integer overflow is undefined behavior.
- Parse numbers with `std::from_chars` and require both a success code and `ptr` at the end of the input. It ignores the locale and rejects leading whitespace and `+`. `std::stoi` skips whitespace and returns 31337 for `"31337 with words"`.
- Keep casts and raw-memory code at interoperability boundaries and document alignment, lifetime, aliasing, and ownership assumptions. Don't cast to silence a diagnostic.

## Concurrency

- Prefer scoped task ownership. A `jthread` requests stop and joins when destroyed; stopping is cooperative, so a blocking operation needs a way to wake. Captured references must outlive the work.
- Protect a compound invariant with a mutex. Atomics alone don't make a multi-step update safe, and `std::atomic<T>` is not guaranteed lock-free. A weaker memory ordering needs a correctness argument, not only a benchmark.
- Name every lock guard: `std::scoped_lock lock(m);`. An unnamed guard unlocks at the semicolon. Lock several mutexes with one `std::scoped_lock`, and wait on a condition variable with a predicate.
- Start with a plain mutex. A reader lock loses to an exclusive lock on short critical sections under contention; switch on profile evidence.
- `const&` does not prove thread safety: another alias may mutate the object.

## Build, diagnostics, and hardening

- In CMake, attach features, include paths, and dependencies to targets, with `PRIVATE`, `PUBLIC`, and `INTERFACE` matching what consumers need. Keep the existing dependency manager and version policy.
- `import std` through CMake needs CMake 4.5, a Ninja generator, and Clang 18.1.2, MSVC 14.36, or GCC 15. Don't move a header-based project to modules unasked.
- Include the header for every name used. libc++ 23 removed many transitive includes, so code relying on them stops compiling.
- Library hardening turns some undefined behavior into a trap, not into a recoverable error. libc++ fast mode (`-D_LIBCPP_HARDENING_MODE=_LIBCPP_HARDENING_MODE_FAST`) is intended for production; its debug mode is not. libstdc++ defines `_GLIBCXX_ASSERTIONS` by default only in unoptimized builds, and GCC's `-fhardened` adds it on GNU/Linux. Reported production overhead is about 0.3%; where the project has no hardening, propose it.
- Run AddressSanitizer and UndefinedBehaviorSanitizer in tests. ThreadSanitizer cannot be combined with AddressSanitizer and needs all code compiled with `-fsanitize=thread`, so give it its own build. UndefinedBehaviorSanitizer reports and continues unless `-fno-sanitize-recover=all` is set, so a run can pass with reports in its log.
- For lifetime diagnostics, Clang 23 adds `-Wlifetime-safety` and suggests `[[clang::lifetimebound]]` annotations; GCC has `-Wdangling-reference`. Where the project runs clang-tidy, `bugprone-use-after-move`, `bugprone-dangling-handle`, `bugprone-unchecked-optional-access`, and `performance-move-const-arg` catch the mistakes above.

## Generated-code defaults to undo

Studies of machine-generated C and C++ report these faults; check a draft for each.

- Compile failures come mostly from missing includes, wrong types, and misread APIs. Confirm an unfamiliar signature in the project's headers or vendor documentation, not from memory.
- Legacy facilities appear, for example `rand` and `srand` instead of `<random>`.
- Among the most critical weaknesses reported in generated C++ are unchecked return values, buffer copies without a size check, out-of-bounds writes, integer overflow, and memory that is never released. Check every status result, bound every copy by the destination size, and let an owning type release memory.
- In one benchmark, generated C++ was about twice as likely as human code to trigger a sanitizer-confirmed runtime violation after controlling for code length and test pass-rate: a passing test run is not evidence of memory safety.

## Example

C++23: parse the whole input and return the failure, not a default.

```cpp
#include <charconv>
#include <expected>
#include <string_view>
#include <system_error>

[[nodiscard]] std::expected<int, std::errc> parse_port(std::string_view text) {
    int port = 0;
    const char* end = text.data() + text.size();
    auto [ptr, ec] = std::from_chars(text.data(), end, port);
    if (ec != std::errc{}) return std::unexpected(ec);
    // without this check "80x" parses as 80
    if (ptr != end) return std::unexpected(std::errc::invalid_argument);
    if (port < 1 || port > 65535) return std::unexpected(std::errc::result_out_of_range);
    return port;
}
```

## Checklist

- [ ] Features exist at the project's selected standard on every supported compiler and library; no minimum version or build setting was raised.
- [ ] Owners, borrowed lifetimes, moves, error paths, and synchronization have explicit contracts.
- [ ] No silent defaults, unchecked results, unsafe narrowing, parsing that accepts trailing input, missing includes, or APIs written from memory.
- [ ] When authorized, use project formatting, warnings, focused tests, and applicable sanitizers. Check invalid input and lifetime boundaries; report checks skipped.

## References

- Standard status: [published standard](https://isocpp.org/std/the-standard), WG21 trip reports for [November 2026](https://herbsutter.com/2026/11/) and [March 2026](https://herbsutter.com/2026/03/).
- GCC: [releases](https://gcc.gnu.org/releases.html), [GCC 16 changes](https://gcc.gnu.org/gcc-16/changes.html), [C++ support](https://gcc.gnu.org/projects/cxx-status.html), [libstdc++ status](https://gcc.gnu.org/onlinedocs/libstdc++/manual/status.html), [libstdc++ macros](https://gcc.gnu.org/onlinedocs/libstdc++/manual/using_macros.html), [instrumentation options](https://gcc.gnu.org/onlinedocs/gcc/Instrumentation-Options.html).
- Clang and libc++: [Clang 23 release notes](https://releases.llvm.org/23.1.0/tools/clang/docs/ReleaseNotes.html), [Clang 22 release notes](https://releases.llvm.org/22.1.0/tools/clang/docs/ReleaseNotes.html), [C++ support](https://clang.llvm.org/cxx_status.html), [libc++ 23 release notes](https://releases.llvm.org/23.1.0/projects/libcxx/docs/ReleaseNotes.html), [libc++ hardening](https://libcxx.llvm.org/Hardening.html), [ThreadSanitizer](https://clang.llvm.org/docs/ThreadSanitizer.html), [UndefinedBehaviorSanitizer](https://clang.llvm.org/docs/UndefinedBehaviorSanitizer.html), [clang-tidy checks](https://clang.llvm.org/extra/clang-tidy/checks/list.html).
- [MSVC release notes](https://learn.microsoft.com/en-us/cpp/overview/what-s-new-for-msvc?view=msvc-180), [CMake C++ modules](https://cmake.org/cmake/help/latest/manual/cmake-cxxmodules.7.html), [CMake target model](https://cmake.org/cmake/help/latest/manual/cmake-buildsystem.7.html).
- [C++ Core Guidelines](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines).
- Abseil tips: [string_view](https://abseil.io/tips/1), [emplace](https://abseil.io/tips/112), [optional](https://abseil.io/tips/163), [dangling](https://abseil.io/tips/180), [reader locks](https://abseil.io/tips/197).
- [Google C++ style guide](https://google.github.io/styleguide/cppguide.html), [Chromium C++ feature list](https://chromium.googlesource.com/chromium/src/+/main/styleguide/c++/c++-features.md), [LLVM coding standards](https://llvm.org/docs/CodingStandards.html), [const data members](https://quuxplusone.github.io/blog/2022/01/23/dont-const-all-the-things/).
- Library contracts: [expected access](https://en.cppreference.com/w/cpp/utility/expected/operator*), [from_chars](https://en.cppreference.com/w/cpp/utility/from_chars), [stoi](https://en.cppreference.com/w/cpp/string/basic_string/stol), [moved-from library objects](https://eel.is/c++draft/lib.types.movedfrom), [jthread](https://eel.is/c++draft/thread.jthread.class).
- Studies: [multi-language analysis](https://arxiv.org/html/2502.01853v2), [LLM-CSEC](https://arxiv.org/html/2511.18966v1), [AI vs. human C++ verification](https://arxiv.org/abs/2607.00107).
