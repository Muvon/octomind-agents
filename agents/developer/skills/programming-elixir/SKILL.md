---
name: programming-elixir
title: "Elixir Best Practices: Processes, Ecto and Phoenix"
description: "Elixir best practices: pattern matching, processes and tasks, Ecto, Phoenix and LiveView, tests. Use when writing or reviewing a mix.exs project."
license: Apache-2.0
compatibility: "Requires Elixir and Erlang/OTP."
rules:
  - match((?i)(^|\b(please|you|lets|let's|to|and|then)\s+)(implement|refactor)\w*\b|\b(compil(e|es|ed|er|ing|ation)|build\s+(error|fail\w*|break\w*)|panic\w*|stack\s*trace|traceback|segfault|unit\s+tests?|(fix|debug)\s+(the\s+|this\s+|a\s+)?(bug|build|crash|error|test|failure)s?|write\s+(a\s+|the\s+)?(function|test|module|class|method|struct)|add\s+(a\s+|an\s+)?(function|method|endpoint|field|test)|\w+\.(ex|exs))\b) file(mix.exs)
  - content(elixir)
---

## Overview

Write Elixir as data transformations with explicit ownership of processes and failures. As of 2026-12: Elixir 1.20.5 is stable (1.21 is a release candidate), Erlang/OTP 29 is the current major, and current libraries are Phoenix 1.8.17, LiveView 1.2.15 and Ecto 3.15.0. Read `mix.exs` and `mix.lock` first: the `elixir:` requirement and locked versions decide which features you may use. A newer toolchain does not authorize raising minimum versions, upgrading dependencies, or changing compiler, formatter or linter settings.

## Mental model

Modules and functions organize code. Processes exist for runtime properties: concurrency, access to a shared resource, error isolation. A supervisor restarts a failed process; it does not restore a database transaction or undo an external side effect. Validate untrusted input at the boundary, then assert the shape you expect and let unexpected data crash the process. Return `{:error, reason}` only for failures the caller can act on.

## Version facts

Use a feature only when the project's minimum version has it. "Warns" means a deprecation warning.

- 1.17 (OTP 25-27): `Duration`, `Date.shift/2`, `to_timeout(hour: 1)`. Warns on `'charlist'` (write `~c"charlist"`) and on decreasing ranges without a step (write `10..1//-1`).
- 1.18 (OTP 25-27): built-in `JSON` (`JSON.encode!/1`, `JSON.decode/2`), so new code needs no JSON dependency. ExUnit `parameterize:` and `group:`. `mix format --migrate`. `unless` is soft-deprecated: write `if`. Warns on `List.zip/1` (use `Enum.zip/1`), `Tuple.append/2` (use `Tuple.insert_at/3`) and `warnings_as_errors` inside `elixirc_options` (pass `--warnings-as-errors`).
- 1.19 (OTP 26-28): warns on `mix do a, b` (use `+`), the Logger `:backends` config (use `:default_handler`) and CLI settings in `def project` (move to `def cli`).
- 1.20 (2026-06-03, OTP 27-29): the compiler infers types for every construct, including guards, function bodies and calls into dependencies; it warns on redundant clauses and unused `require`. Warns on `File.stream!(path, modes, lines_or_bytes)` (swap the last two), an unpinned size in a bit pattern (write `<<x::size(^n)>>`), `Logger.enable/1` and `Logger.disable/1` (use `Logger.put_process_level/2`, `Logger.delete_process_level/1`) and `xref: [exclude: ...]` (use `elixirc_options: [no_warn_undefined: ...]`).
- 1.21 (release candidate): soft-deprecates `String.to_atom/1` and `:"a_#{b}"` in favor of `String.to_unsafe_atom/1`. Do not use 1.21 names on 1.20.
- Phoenix 1.8: scopes in generators; `use Phoenix.Controller` warns without `:formats`.
- LiveView 1.1: colocated hooks, `:key` on `:for`, LazyHTML replaces Floki in tests. 1.2: tests warn on a `phx-change` form without `id`.
- Ecto 3.13: `Repo.transact/2`; `Repo.transaction/2` is soft-deprecated. 3.15: `validate_length/3` counts codepoints by default; inserting a struct whose association field holds a changeset raises (use `put_assoc/4`).

## Types

- A type warning marks code that fails for every type the compiler inferred: fix it, or restructure so the compiler can prove the type.
- Signatures for the new type system are not released. Keep `@spec` and `@type`; do not copy `$ integer() -> integer()` lines from talks or posts.
- `%User{user | name: n}` warns unless the compiler can prove `user` is a `User`. Match `%User{} = user` where the variable is bound.

## Functions and data

- Read a required key with `map.key` or a pattern match, so a missing key raises at that line. Use `map[:key]` only for an optional key.
- Use `and`, `or`, `not` when the operands are booleans; they raise when the first operand is not a boolean.
- Keep `with` to the success path. Normalize each error shape in the function that produces it; use `else` only for one action that applies to every error.
- Do not pipe the `{:ok, _} | {:error, _}` result of a side-effecting function into the next function; branch with `case` or `with`.
- An option must not change the return type: write a second function. Replace overlapping boolean options with one atom option, such as `role: :admin`.
- Do not use `try/rescue` for control flow; call the tuple-returning function. When a failure means a bug or a broken dependency, raise: use the `!` variant or match `{:ok, value} = ...`.
- Don't add a catch-all clause that returns a success default for malformed data.
- Map external strings to atoms through explicit clauses or `String.to_existing_atom/1`. Atoms are never garbage collected, and the VM limit is 1 048 576.
- Name predicates `valid?`; reserve `is_valid` for guard-safe macros.
- Read application configuration at runtime, inside functions. `Application.get_env/3` in a module attribute freezes the build-time value; when a compile-time read is required, use `Application.compile_env/3`. Do not call `Mix.env/0` in application code. A library takes options as arguments, not from the application environment.
- Write a macro only when a function cannot do the job. Do not build module names with `Module.concat/2` in a module body or macro: the compiler stops tracking the dependency.

## Processes and tasks

- A GenServer around plain calculations queues every caller behind one process. Keep domain logic in pure functions and call them from the callbacks.
- One module owns the interface of each process. Other modules call its functions, never `GenServer.call` on it.
- `start_link/3` blocks until `init/1` returns. Return `{:ok, state, {:continue, :load}}` and do slow setup in `handle_continue/2`.
- `GenServer.call/3` waits 5000 ms by default, then the caller exits. The server may still finish the request; if the caller caught the exit, the late reply lands in its mailbox. Before retrying a mutation, assume it happened. Prefer call over cast when unsure: call gives back-pressure.
- Sending a message copies it, and so does a closure given to a task or `spawn`. Pass the fields the receiver needs, not a `conn`, a socket or a whole state.
- A supervisor allows 3 restarts in 5 seconds by default (`:max_restarts`, `:max_seconds`), then exits with `:shutdown`. `Registry` needs a `name:` in its child spec; give a `DynamicSupervisor` one when other processes address it by name.
- `Task.async/1` links the task to the caller, and the task must be awaited. Inside a GenServer use `Task.Supervisor.async_nolink/3` and handle both the reply and the `:DOWN` message.
- `Task.async_stream/3` defaults to `max_concurrency: System.schedulers_online()`, `timeout: 5000`, `on_timeout: :exit` (the caller exits) and `ordered: true` (results are buffered). Set each one for the downstream system. Use `Task.Supervisor.async_stream_nolink` when a failing task must not stop the caller.
- Start every long-running process under a supervisor; start processes created at runtime with `DynamicSupervisor.start_child/2`, not a bare `start_link` from a request handler.
- Choose the supervisor strategy from the dependencies between children: `:one_for_one` only when children are independent, `:rest_for_one` when a child needs those started before it (a poller that uses a connection starts after it), `:one_for_all` when they cannot work apart.
- Supervision is not durable storage. Work that must survive node loss goes through the project's job queue, with idempotent effects.

## Ecto, Phoenix and LiveView

- Back every race-sensitive rule with a database constraint and its changeset counterpart, such as `unique_constraint/3`. `unsafe_validate_unique/4` only gives early feedback.
- Do not list fields the program sets, such as `user_id`, in `cast/3`; set them on the struct.
- On Ecto 3.13+, group dependent writes with `Repo.transact/2`: the function returns `{:ok, value}` or `{:error, reason}`, and an error rolls back. An `Ecto.Multi` failure returns `{:error, failed_operation, failed_value, changes_so_far}` after rolling back the earlier writes. No transaction undoes an external API call.
- Preload associations in the query when a template reads them.
- When the project uses Phoenix 1.8 scopes, pass `current_scope` as the first argument of context functions and filter queries by it.
- Authorize on the server in every `handle_event/3` as well as in `mount/3`; a hidden button is not a permission check.
- `assign_async/3` and `start_async/3` run a task linked to the LiveView. The `assign_async/3` function returns `{:ok, %{key: value}}` or `{:error, reason}`. Bind what it needs before the closure; passing the socket copies it into the task.
- Render large or growing collections with streams. The container needs an `id` and `phx-update="stream"`, and each child takes its `id` from the stream tuple. Streams cannot be counted or enumerated: keep counts in a separate assign.
- Build forms with `to_form/2` and read `@form[:field]`; do not use `<.form let={f}>` or read a changeset in a template.
- Use a LiveComponent only for a strong, specific need. On LiveView 1.1+ write client code as a colocated hook, not an inline `<script>`, and add `:key={item.id}` to a `:for` over a plain list.

## Generated-code defaults to undo

Phoenix (in the `AGENTS.md` of new projects) and `usage_rules` ship these corrections for coding agents.

- `list[i]` does not work on lists. Use pattern matching or `Enum.at/2`.
- A variable rebound inside `if`, `case` or `cond` keeps its old value outside the block. Bind the result of the block instead.
- There is no `return` and no early exit. Use function clauses, `case` or `with`.
- `%{}` in a pattern matches every map. Guard with `map_size(map) == 0` for an empty one.
- Structs do not support `struct[:field]`. Use `struct.field`, and `Ecto.Changeset.get_field/2` for changesets.
- Put one module in a file; nesting several can cause cyclic dependencies.
- Add no dependency for date and time arithmetic; zone-aware work needs a time zone database.
- Prepend with `[x | list]` instead of `list ++ [x]`.

## Tests

- Start processes with `start_supervised!/1`: the test supervisor stops them before the next test starts.
- Do not call `Process.sleep/1` to wait. Monitor the process and `assert_receive {:DOWN, ^ref, :process, ^pid, _}`, or call `:sys.get_state/1` to wait until a server has handled earlier messages.
- Set `async: true` only when the module changes no global state. On 1.18+, `group:` keeps modules that share a resource apart.

## Example

Bounded fan-out with every default decided:

```elixir
def sync_all(accounts) do
  # Tasks copy what they capture: send ids, not account structs.
  ids = Enum.map(accounts, & &1.id)

  Billing.TaskSupervisor
  |> Task.Supervisor.async_stream_nolink(ids, &sync_one/1,
    max_concurrency: 4, # the billing API allows 4 parallel requests
    timeout: to_timeout(second: 15), # Elixir 1.17+
    on_timeout: :kill_task, # the default :exit would stop the caller
    ordered: false,
    zip_input_on_exit: true
  )
  |> Enum.reduce(%{ok: [], failed: []}, fn
    {:ok, {:ok, id}}, acc -> %{acc | ok: [id | acc.ok]}
    {:ok, {:error, reason}}, acc -> %{acc | failed: [reason | acc.failed]}
    {:exit, {id, reason}}, acc -> %{acc | failed: [{id, reason} | acc.failed]}
  end)
end
```

A crash or timeout arrives as `{:exit, {id, reason}}`, so every account ends in one of the two lists.

## Checklist

- Minimum Elixir, OTP and locked library versions are read; nothing above them is used; no project setting changed.
- Each process has a runtime reason and one owning module.
- Each task has a decided link, concurrency bound and timeout action; results and exits are consumed.
- Required keys are asserted; no atom comes from input.
- Invariants have database constraints; every event is authorized on the server.
- When you may run commands: `mix format --check-formatted`, `mix compile --warnings-as-errors`, `mix test`, plus Credo or Dialyzer if configured. No type warning remains.

## References

- [Elixir 1.20 changelog](https://hexdocs.pm/elixir/changelog.html), [1.19](https://github.com/elixir-lang/elixir/blob/v1.19/CHANGELOG.md), [1.18](https://github.com/elixir-lang/elixir/blob/v1.18/CHANGELOG.md), [1.17](https://github.com/elixir-lang/elixir/blob/v1.17/CHANGELOG.md), [1.21.0-rc.0](https://github.com/elixir-lang/elixir/releases/tag/v1.21.0-rc.0)
- [Compatibility and deprecations](https://hexdocs.pm/elixir/compatibility-and-deprecations.html) and [gradual set-theoretic types](https://hexdocs.pm/elixir/gradual-set-theoretic-types.html)
- Anti-patterns: [code](https://hexdocs.pm/elixir/code-anti-patterns.html), [design](https://hexdocs.pm/elixir/design-anti-patterns.html), [process](https://hexdocs.pm/elixir/process-anti-patterns.html), [macro](https://hexdocs.pm/elixir/macro-anti-patterns.html)
- [GenServer](https://hexdocs.pm/elixir/GenServer.html), [Supervisor](https://hexdocs.pm/elixir/Supervisor.html), [Task](https://hexdocs.pm/elixir/Task.html), [Task.Supervisor](https://hexdocs.pm/elixir/Task.Supervisor.html), [Application](https://hexdocs.pm/elixir/Application.html), [naming conventions](https://hexdocs.pm/elixir/naming-conventions.html)
- [ExUnit.Case](https://hexdocs.pm/ex_unit/ExUnit.Case.html) and [ExUnit.Callbacks](https://hexdocs.pm/ex_unit/ExUnit.Callbacks.html)
- [Phoenix changelog](https://hexdocs.pm/phoenix/changelog.html), [scopes](https://hexdocs.pm/phoenix/scopes.html), [1.8 release post](https://www.phoenixframework.org/blog/phoenix-1-8-released) and [usage rules](https://github.com/phoenixframework/phoenix/tree/v1.8/usage-rules)
- [LiveView changelog](https://hexdocs.pm/phoenix_live_view/changelog.html), [1.1 changelog](https://hexdocs.pm/phoenix_live_view/1.1.0/changelog.html), [async operations](https://hexdocs.pm/phoenix_live_view/Phoenix.LiveView.html), [security model](https://hexdocs.pm/phoenix_live_view/security-model.html)
- [Ecto changelog](https://hexdocs.pm/ecto/changelog.html), [Ecto.Repo](https://hexdocs.pm/ecto/Ecto.Repo.html), [Ecto.Changeset](https://hexdocs.pm/ecto/Ecto.Changeset.html), [Ecto.Multi](https://hexdocs.pm/ecto/Ecto.Multi.html)
- [To spawn, or not to spawn?](https://www.theerlangelist.com/article/spawn_or_not) and [Good and Bad Elixir](https://keathley.io/blog/good-and-bad-elixir.html)
- [usage_rules Elixir and OTP rules](https://github.com/ash-project/usage_rules/tree/main/usage-rules) and [Credo checks](https://hexdocs.pm/credo/Credo.Check.Warning.ApplicationConfigInModuleAttribute.html)
- [Precision in type system design](https://dashbit.co/blog/precision-in-type-system-design)
