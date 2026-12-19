---
name: programming-python
title: "Python Best Practices: Types, Errors and Packaging"
description: "Python best practices: type hints and data modeling, errors and logging, modules, packaging and concurrency. Use when writing or reviewing Python code."
license: Apache-2.0
compatibility: "Requires the Python interpreter and environment selected by the project."
capabilities: programming-python
rules:
  - match((?i)(^|\b(please|you|lets|let's|to|and|then)\s+)(implement|refactor)\w*\b|\b(compil(e|es|ed|er|ing|ation)|build\s+(error|fail\w*|break\w*)|panic\w*|stack\s*trace|traceback|segfault|unit\s+tests?|(fix|debug)\s+(the\s+|this\s+|a\s+)?(bug|build|crash|error|test|failure)s?|write\s+(a\s+|the\s+)?(function|test|module|class|method|struct)|add\s+(a\s+|an\s+)?(function|method|endpoint|field|test)|\w+\.(py))\b) file(pyproject.toml)
  - match((?i)(^|\b(please|you|lets|let's|to|and|then)\s+)(implement|refactor)\w*\b|\b(compil(e|es|ed|er|ing|ation)|build\s+(error|fail\w*|break\w*)|panic\w*|stack\s*trace|traceback|segfault|unit\s+tests?|(fix|debug)\s+(the\s+|this\s+|a\s+)?(bug|build|crash|error|test|failure)s?|write\s+(a\s+|the\s+)?(function|test|module|class|method|struct)|add\s+(a\s+|an\s+)?(function|method|endpoint|field|test)|\w+\.(py))\b) file(setup.py)
  - match((?i)(^|\b(please|you|lets|let's|to|and|then)\s+)(implement|refactor)\w*\b|\b(compil(e|es|ed|er|ing|ation)|build\s+(error|fail\w*|break\w*)|panic\w*|stack\s*trace|traceback|segfault|unit\s+tests?|(fix|debug)\s+(the\s+|this\s+|a\s+)?(bug|build|crash|error|test|failure)s?|write\s+(a\s+|the\s+)?(function|test|module|class|method|struct)|add\s+(a\s+|an\s+)?(function|method|endpoint|field|test)|\w+\.(py))\b) file(setup.cfg)
  - match((?i)(^|\b(please|you|lets|let's|to|and|then)\s+)(implement|refactor)\w*\b|\b(compil(e|es|ed|er|ing|ation)|build\s+(error|fail\w*|break\w*)|panic\w*|stack\s*trace|traceback|segfault|unit\s+tests?|(fix|debug)\s+(the\s+|this\s+|a\s+)?(bug|build|crash|error|test|failure)s?|write\s+(a\s+|the\s+)?(function|test|module|class|method|struct)|add\s+(a\s+|an\s+)?(function|method|endpoint|field|test)|\w+\.(py))\b) file(requirements.txt)
  - content(python)
---

## Overview

Write Python whose data contracts, effects and failure behavior are explicit. As of 2026-12: Python 3.15.2 (2026-10-25) is the newest stable release, 3.15 and 3.14 receive bugfixes, 3.11 to 3.13 receive security fixes only, and 3.10 reached end of life on 2026-10-01. Read `requires-python`, environment pins, lockfiles, linter and type-checker settings, and CI before writing. Use only syntax and library features that every supported interpreter has. A newer interpreter or tool on the machine does not authorize raising the minimum version, changing settings, or replacing tools during unrelated work.

## Mental model

Annotations describe a contract; only validation enforces it. Parse untrusted input once at the boundary into small typed values and pass those inward. An error either reaches a caller that can act on it or stops the program: a handler that returns a default hides the failure. A function or module is enough until a class solves a concrete lifecycle or substitution problem.

## What each minimum version allows

A feature is usable only when the minimum version is at or above its line.

- 3.10: `X | None` unions, `match`, `zip(strict=True)`, dataclass `slots=True` and `kw_only=True`.
- 3.11: `asyncio.TaskGroup`, `asyncio.timeout()`, `except*`, `typing.Self`, `tomllib`, `StrEnum`, `datetime.UTC`, `exc.add_note()`.
- 3.12: `type Alias = ...` and `def first[T](...)`, `@typing.override`, `itertools.batched`. `datetime.utcnow()` and `utcfromtimestamp()` are deprecated. `distutils` is removed and a new venv has no `setuptools`.
- 3.13: `TypeIs`, `warnings.deprecated`, `copy.replace`, type-parameter defaults, `ReadOnly` TypedDict items. Nineteen legacy modules such as `cgi` and `telnetlib` are removed.
- 3.14: annotations are evaluated lazily, so forward references need no quotes; `from __future__ import annotations` is deprecated but behaves as before. T-strings (`t"..."`) produce a `Template`, not a `str`. A `return`, `break` or `continue` that leaves a `finally` block emits `SyntaxWarning`. `asyncio.get_event_loop()` raises `RuntimeError` when no loop exists and the asyncio policy classes are deprecated: use `asyncio.run(main(), loop_factory=...)`. `forkserver` replaces `fork` as the default start method on POSIX platforms other than macOS. `tarfile` extraction defaults to the `data` filter. The free-threaded build is officially supported.
- 3.15: `lazy import` at module scope, built-in `frozendict` and `sentinel`, unpacking in comprehensions (`[*xs for xs in groups]`), `TaskGroup.cancel()`, `TypedDict` `closed=` and `extra_items=`, and `profiling.sampling`, which attaches to a running PID. Text I/O defaults to UTF-8 on every platform.

Traps:

- Don't assume annotations are evaluated eagerly or are strings. Read them with `annotationlib.get_annotations(obj, format=Format.FORWARDREF)` or `typing.get_type_hints`; evaluating annotations can execute code.
- T-strings do not escape HTML or parameterize SQL by themselves; a processor must.
- A lazy import raises its error at first use, not at import time. Don't make a module lazy when its import registers plugins or must fail at startup. Code that also runs on older interpreters lists the modules in `__lazy_modules__` instead.
- `frozendict` is not a `dict` subclass: check `collections.abc.Mapping` where both are valid.
- Keep passing `encoding="utf-8"` while any supported interpreter is older than 3.15.
- From 3.15 a `@contextmanager` function used as a decorator stays open while the decorated `async def` or generator runs. Before 3.15 it exits when the coroutine or generator object is created; use `with` inside the body there.

## Types and data

- Annotate public boundaries and non-obvious internal contracts; use `list[T]`, `dict[K, V]` and `T | None` on supported versions.
- Parameters take the abstract type the function needs (`Iterable`, `Sequence`, `Mapping`); return values use the concrete type (`list`, `dict`). Avoid union return types: every caller then needs an `isinstance` check.
- Use `object` for a value the function accepts without inspecting, and `Any` only where the type cannot be expressed. Annotate `float`, not `int | float`.
- `TypedDict` describes shape without runtime validation. A runtime-checkable `Protocol` checks that methods exist, not their signatures. Use `TypeIs` only when the predicate identifies the type exactly.
- Use dataclasses for records: `frozen=True` when reassignment is unwanted, `slots=True` when its restrictions fit, `default_factory` for mutable defaults. Frozen fields do not freeze nested lists or dictionaries.
- Prefer a dataclass over a named tuple for a new API: a named tuple commits you to index and attribute access for good.
- Keep `__init__` to assigning attributes. Put I/O, parsing and async setup in a `classmethod` factory, so callers and tests can build the object without the side effect.
- Prefer composition; subclass to share code mainly to bend a class you do not control. Describe the interface with a `Protocol`.
- Choose strict validation or explicit coercion deliberately; don't let a serializer or modeling library quietly change the input contract.
- Use timezone-aware datetimes: `datetime.now(UTC)`, or `timezone.utc` before 3.11. `utcnow()` returns a naive value.
- Pass `zip(a, b, strict=True)` when lengths must match: plain `zip` truncates silently.
- Don't put `functools.cache` or `lru_cache` on a method: the cache keeps every instance alive.

## Errors and logging

- Catch the specific exception where recovery is possible, and keep the `try` body to the call that raises it: a wide body hides unrelated errors. Catch `Exception` only to re-raise, or at an isolation point (worker loop, request handler) that records the failure.
- Preserve the cause with `raise ... from exc`. Add a domain exception when callers need the distinction. Delete a handler that only re-raises.
- Don't replace missing required configuration, failed I/O or invalid input with a default. Suppress only a named, expected failure. Keep sensitive input out of exception messages and logs.
- Validate with `if` and `raise`, not `assert`: assertions are not guaranteed to run.
- Pass `check=True` to `subprocess.run`, or `check=False` when you read `returncode` yourself, and a `timeout` to every `requests` call. Otherwise failures pass silently and requests can hang forever.
- Log through `logging.getLogger(__name__)` and pass values as arguments (`logger.info("loaded %s", path)`), not in an f-string, so formatting happens only when emitted. Use `logger.exception` inside a handler to keep the traceback. A library adds no handler except `NullHandler` and does not log to the root logger.

## Resources, modules and packaging

- Release resources with `with` or `ExitStack`; finalizers and garbage collection do not guarantee timely cleanup.
- Keep import time free of heavy work and global configuration changes.
- Public submodules are valid APIs. Don't re-export everything from `__init__.py`: it is unnecessary and can introduce import cycles.
- In `pyproject.toml`, write `license` as an SPDX expression string (the table form is deprecated), avoid an upper bound on `requires-python`, and put dev and test dependencies in `[dependency-groups]`, which stay out of package metadata.
- An application pins every dependency, transitive ones included, to exact versions in a lockfile kept apart from the loose requirements, and commits it. With uv: commit `uv.lock` and pass `--locked` in CI, so a stale lockfile fails instead of being rewritten.
- Run `python -m pip`, not bare `pip`, so the install goes to the interpreter you named.
- A new pytest project uses a `src/` layout and `--import-mode=importlib`, so tests import the installed package.

## Concurrency

- On a GIL-enabled interpreter, CPU-bound Python needs processes, isolated interpreters or native code that releases the GIL; threads help only blocking I/O and such native code.
- Start related tasks in `asyncio.TaskGroup`: after the first failure it cancels the siblings and waits for them. `asyncio.gather` leaves the other awaitables running when one raises. Store the result of a bare `asyncio.create_task`: the loop holds only a weak reference, so it can be garbage-collected mid-run.
- Don't give an async function a `timeout` parameter. The caller wraps the call in `async with asyncio.timeout(...)`, so one deadline covers the whole operation.
- Clean up in `try/finally` and let `CancelledError` propagate; swallowing it breaks task groups and timeouts.
- Don't block the event loop: no `time.sleep`, `requests` call or blocking `open` inside `async def`. Use an async library or `asyncio.to_thread`, and wait on an `asyncio.Event` instead of polling with `sleep`. Cancelling an awaiting coroutine does not stop a thread that is already running.
- A free-threaded build runs threads in parallel, but importing an extension not marked as supporting it re-enables the GIL; check `sys._is_gil_enabled()`. Guard compound shared mutations with `threading.Lock` instead of relying on container internals, and don't share one iterator between threads.
- For process pools, keep entry points importable and guard startup with `if __name__ == "__main__":`. `InterpreterPoolExecutor` (3.14) gives isolated interpreters, not shared mutable globals.

## Defaults of generated code to undo

Studies of machine-generated code report these patterns. Check your output for them.

- An API recalled from memory may be deprecated or gone in the installed version. Read the pinned version's documentation or source before calling an API this repository does not already use.
- A package name can be invented. Before adding a dependency, confirm on the package index that the name exists and is the project you mean.
- Generated code tends to fail quietly: a broad `try/except`, for example a handler that logs and returns a default. Let the error propagate unless the contract names a fallback.
- The opposite gap also occurs: missing `None` checks and early returns on error paths the contract does name. Handle those.
- I/O repeated inside a loop: read once, batch the queries.
- Generic names and drift from the repository's idioms: copy naming, layout and error style from neighboring code.
- Legacy idioms from older training data: `typing.List` and `Optional[X]` where `list[X]` and `X | None` are allowed, `asyncio.get_event_loop().run_until_complete(...)` instead of `asyncio.run(...)`, `datetime.utcnow()`, `open()` without `with`.

## Example

A factory builds the frozen record. An absent value gets the default; an invalid one fails with its cause:

```python
from collections.abc import Mapping
from dataclasses import dataclass
from typing import Self  # 3.11+

DEFAULT_WORKERS = 4


@dataclass(frozen=True, slots=True, kw_only=True)
class PoolConfig:
    workers: int

    @classmethod
    def from_env(cls, env: Mapping[str, str]) -> Self:
        raw = env.get("WORKERS")
        if raw is None:
            return cls(workers=DEFAULT_WORKERS)
        try:
            workers = int(raw)
        except ValueError as exc:
            raise ValueError("WORKERS must be an integer") from exc
        if workers < 1:
            raise ValueError("WORKERS must be at least 1")
        return cls(workers=workers)
```

## Checklist

- [ ] Syntax and library calls exist on every supported Python version and interpreter build.
- [ ] Input is validated at the boundary; truthiness checks, mutable defaults and naive datetimes don't change meaning.
- [ ] No handler hides a failure; causes are chained; cleanup, cancellation and worker shutdown preserve the contract.
- [ ] New dependencies and unfamiliar library calls were checked against the package index and the installed version.
- [ ] When authorized, run the project's formatter, linter, type checker and focused tests; report skipped checks without installing missing tools implicitly.

## References

- Releases: [status](https://devguide.python.org/versions/), [3.15.2](https://www.python.org/downloads/release/python-3152/), [3.15](https://docs.python.org/3.15/whatsnew/3.15.html), [3.14](https://docs.python.org/3.15/whatsnew/3.14.html), [3.13](https://docs.python.org/3.15/whatsnew/3.13.html), [3.12](https://docs.python.org/3.15/whatsnew/3.12.html), [3.11](https://docs.python.org/3.15/whatsnew/3.11.html), [3.10](https://docs.python.org/3.15/whatsnew/3.10.html).
- Library: [asyncio tasks](https://docs.python.org/3.15/library/asyncio-task.html), [free threading](https://docs.python.org/3.15/howto/free-threading-python.html), [annotationlib](https://docs.python.org/3.15/library/annotationlib.html), [logging](https://docs.python.org/3.15/howto/logging.html), [tarfile](https://docs.python.org/3.15/library/tarfile.html).
- Typing and style: [typing practices](https://typing.python.org/en/latest/reference/best_practices.html), [PEP 8](https://peps.python.org/pep-0008/), [Google style guide](https://google.github.io/styleguide/pyguide.html), [Ruff rules](https://docs.astral.sh/ruff/rules/).
- Packaging and tests: [pyproject.toml](https://packaging.python.org/en/latest/guides/writing-pyproject-toml/), [dependency groups](https://packaging.python.org/en/latest/specifications/dependency-groups/), [uv sync](https://docs.astral.sh/uv/concepts/projects/sync/), [pytest practices](https://docs.pytest.org/en/stable/explanation/goodpractices.html).
- Maintainer essays: Schlawack on [subclassing](https://hynek.me/articles/python-subclassing-redux/), [asyncio](https://hynek.me/articles/waiting-in-asyncio/), [pinning](https://hynek.me/articles/semver-will-not-save-you/); Cannon on [named tuples](https://snarky.ca/dont-use-named-tuples-in-new-apis/), [pip](https://snarky.ca/why-you-should-use-python-m-pip/); Glyph on [constructors](https://blog.glyph.im/2025/04/stop-writing-init-methods.html); McGugan on [tasks](https://textual.textualize.io/blog/2023/02/11/the-heisenbug-lurking-in-your-async-code/); Smith on [timeouts](https://vorpus.org/blog/timeouts-and-cancellation-for-humans/).
- Generated code: [deprecated APIs](https://arxiv.org/abs/2406.09834), [API evolution](https://arxiv.org/abs/2604.09515), [package hallucinations](https://arxiv.org/abs/2605.17062), [quiet failures](https://arxiv.org/abs/2604.17587), [pull-request comparison](https://www.coderabbit.ai/blog/state-of-ai-vs-human-code-generation-report), [training cut-offs](https://simonwillison.net/2025/Mar/11/using-llms-for-code/).
