---
name: programming-ruby
title: "Ruby and Rails Best Practices: Errors, Jobs, Data"
description: "Ruby and Rails best practices: errors and timeouts, untrusted input, concurrency, ActiveRecord persistence and Active Job. Use when writing Ruby or Rails."
license: Apache-2.0
compatibility: "Requires a supported Ruby and Bundler; Rails guidance applies only to Rails projects."
rules:
  - match((?i)(^|\b(please|you|lets|let's|to|and|then)\s+)(implement|refactor)\w*\b|\b(compil(e|es|ed|er|ing|ation)|build\s+(error|fail\w*|break\w*)|panic\w*|stack\s*trace|traceback|segfault|unit\s+tests?|(fix|debug)\s+(the\s+|this\s+|a\s+)?(bug|build|crash|error|test|failure)s?|write\s+(a\s+|the\s+)?(function|test|module|class|method|struct)|add\s+(a\s+|an\s+)?(function|method|endpoint|field|test)|\w+\.(rb))\b) file(Gemfile)
  - content(ruby)
---

## Overview

As of 2026-12: Ruby 4.0.10 is the current stable release and 3.4.13 is also in normal maintenance; 3.3 gets security and selected fixes until 2027-03-31 (expected); 3.2 reached end of life on 2026-04-01; 4.1.0-preview1 is a preview, not a target. Rails 8.1.4.1 is the latest Rails; 8.0 left security support on 2026-11-07 and 7.2.4 was the last 7.2 release, so treat both as upgrade candidates. Read `.ruby-version`, the Gemfile, the lockfile and any gemspec `required_ruby_version` before using a feature. A newer installed Ruby, Bundler or Rails does not authorize raising the project's minimum version or changing `.rubocop.yml` or other project settings.

## Mental model

Ruby checks almost nothing before run time, so names, argument shapes and failure contracts carry the design. An error raised at the boundary costs less than a `nil` that travels. Keep behavior on the object that owns the data; Sandi Metz's rule is to prefer duplication over the wrong abstraction. In Rails, callbacks, transactions and jobs run at different times and fail differently.

## Version gates

Use a feature only when the project's minimum Ruby is at least the listed version. A bundled gem is a gem installed with Ruby that Bundler loads only when the Gemfile or gemspec declares it.

- 3.2: `Data.define`. Anonymous `*` and `**` parameters can be passed on to another call (anonymous `&` since 3.1). `Regexp.timeout=` and `Regexp.new(source, timeout:)` bound match time.
- 3.3: `RubyVM::YJIT.enable` turns YJIT on at run time.
- 3.4: `it` refers to the only block parameter. Mutating a string literal in a file with no `frozen_string_literal` comment warns under `-W:deprecated`. Error messages quote with `'` and name the class (`'Object#foo'`), and `Hash#inspect` prints `{user: 1}` and `{"user" => 1}`: do not assert on message or inspect text. `base64`, `bigdecimal`, `csv`, `drb` and `mutex_m` became bundled gems.
- 4.0: `Set` and `Pathname` are core classes. `Array#rfind`. `instance_variables_to_inspect` keeps secrets out of `#inspect`. `Socket.tcp` and `TCPSocket.new` take `open_timeout:`.
- 4.0 removals: process creation through `Kernel#open("| cmd")`, `Ractor.yield` and `Ractor#take` (use `Ractor::Port`), `SortedSet`, the `cgi` library except `cgi/escape`, `--rjit`. `Net::HTTP` no longer adds a default `Content-Type` to requests with a body: set it. `ostruct`, `logger`, `benchmark`, `irb` and `rdoc` became bundled gems.
- 4.0 experimental: `Ruby::Box`, ZJIT (not advised for production) and Ractor. Do not introduce them.
- 4.1 preview, not released: deprecates `ruby2_keywords` (removal planned for 4.4), removes `ObjectSpace._id2ref`, freezes every `Regexp` except instances of subclasses and the string `Symbol#to_s` returns, and moves `prism` to bundled gems. Do not rely on the old behavior in new code.

## Values and control flow

- Define value records as `Point = Data.define(:x, :y)`, with a block for methods. `class Point < Data.define(...)` adds a needless class level. Every member is required, positionally or by keyword; to convert or default, override `initialize` with keywords and call `super`. `with` returns a changed copy. Members are not deep-frozen. Avoid `OpenStruct`: RuboCop flags it for performance, compatibility and security, and it needs a Gemfile entry on 4.0.
- Use `it` only in a one-line block; name the parameter in multi-line or nested blocks.
- Delegate all arguments with `def call(...) = target(...)` or with explicit `*args, **kwargs, &block`. Add `ruby2_keywords` only for a gem that still runs on Ruby 2.6.
- Use `fetch` for required hash, `ENV` and configuration keys; use `[]`, `dig` and `&.` only where absence is valid. Replace a chain of `&.` with `.` and one explicit check where `nil` is legal.
- Parse numbers with `Integer(text, 10)` and `Float(text)`; `"".to_i` is `0`. `Integer` still ignores surrounding whitespace and embedded underscores, and with no base reads `"0100"` as octal and `"0x1A"` as hex. A non-zero base requires a string. Pass `exception: false` to get `nil` in place of an error.
- `return` in a block exits the enclosing method, and raises `LocalJumpError` once that method has returned; `next` ends the block call.
- Call `public_send`, not `send`, so visibility still applies. Avoid monkeypatching and needless metaprogramming.
- Keep the project's `frozen_string_literal` policy in new files. Build a mutable buffer with `+""`, not by mutating a literal.

## Errors, timeouts and untrusted input

- Rescue the specific class at the place that recovers or translates. A bare `rescue` catches `StandardError`. Never rescue `Exception`: it traps signals and `exit`. Prefer a standard-library class such as `ArgumentError` or `KeyError` over a new exception class.
- Do not use `rescue nil`, the `rescue` modifier, an empty `rescue`, or a fallback empty collection that turns failed I/O or bad data into success. Do not `return` from `ensure`: the return replaces the exception.
- When wrapping a failure in another exception, raise it from inside the `rescue` so the original stays as `cause`, or pass `cause:` explicitly when raising outside it; a message string alone discards the original class and backtrace.
- Prefer the operation's own limits over `Timeout.timeout` for I/O; it cannot enforce a limit on code that rescues the exception or sits in an `ensure`. Use `open_timeout`, `read_timeout` and `write_timeout` on `Net::HTTP`, `Regexp.timeout` for patterns run on untrusted text.
- Parse untrusted JSON with `JSON.parse`. `JSON.load` can build arbitrary objects through `create_additions`. `YAML.load` now calls `safe_load`: allow what a document needs with `permitted_classes:` or `aliases: true`, and do not switch to `unsafe_load`. Never pass untrusted data to `Marshal.load`, `Kernel#open` or `URI.open`.
- To serialize custom types, use a `JSON::Coder` block (in Ruby 4.0's json); a `to_json` override changes the whole process.
- Retry only identified transient failures, with a bound, counting side effects already performed.

## Concurrency

- Only `nil` and `false` are falsey, so `||=` does not cache those results. `||=` is also a check followed by an assignment, not one atomic step: two threads can both compute. Accept that only for an idempotent computation; otherwise assign eagerly or hold a `Mutex`. A `Hash.new` default proc that writes to the hash is not thread-safe either.
- Do not raise thread counts assuming a Rails app waits on I/O. Jean Boussier's analysis concludes most are not I/O-bound, and Rails lowered the generated Puma default from 5 threads to 3. Change thread or process counts only with a measurement.

## Dependencies and tooling

- Run tools through `bundle exec` or binstubs. Bundler 4 ships with Ruby 4.0 and no longer remembers `bundle install` flags: `--deployment`, `--frozen`, `--path`, `--without` and `--with` are gone, so use `bundle config set --local without development test`. `bundle install --binstubs` became `bundle binstubs <gem>`. Write `bundle install` in scripts, not bare `bundle`.
- Bundler 4 refuses a second global `source` and global `path` or `git` sources. Use a `source "..." do` block or per-gem `path:` and `git:`.
- New lockfiles get a `CHECKSUMS` section. `bundle lock --add-checksums` adds it to an existing lockfile; run it only when asked.
- Declare a gem that Ruby moved to bundled gems before requiring it. Do not add any other gem for a task the standard library or an existing dependency covers.
- Before a Ruby upgrade, run the tests with `-W:deprecated` or `Warning[:deprecated] = true`.

## Generated-code defaults to undo

Linters and reviews of machine-written Ruby report these habits.

- Defensive code around values that cannot be `nil` or calls that cannot fail: `rescue nil`, `&.` chains, `user && user.name`. Call the method and let a real error surface.
- Silencing RuboCop with `# rubocop:disable`. Fix the offense.
- Hoarding: commented-out code, `OldName = NewName` aliases and unused variables kept "for compatibility", a leftover `binding.pry`. Delete them.
- Emoji or typographic Unicode in code and log strings.
- A new service object, concern, query layer or gem where the application already solves it another way. Match the neighboring code.
- A hand-written loop with an accumulator where one method names the operation: use `tally`, `group_by`, `sum`, `max_by`, `partition` or `each_slice` first.
- Removing a callback, validation or authorization check because it looks redundant in the file being edited. Find what depends on it first.

## Rails persistence and jobs

- Follow the application's layering. 37signals keeps thin controllers that call models directly and shallow jobs that delegate to models. GitLab avoids new Active Record callbacks because their invocation order is not obvious. Add neither a layer nor a callback the surrounding code does not already use.
- On Rails 8, `params.expect` is the preferred way to require and permit; it is stricter about arrays versus hashes and answers 400 on a missing key. It does not authorize.
- Back uniqueness and cross-record invariants with database constraints and locks; a validation alone loses races.
- A transaction covers database work on its connection, not HTTP calls or in-memory state. `save` returning false does not roll back; use `save!` when failure must abort.
- `ActiveRecord::Rollback` rolls back and is then swallowed. Raised in a nested `transaction` block it rolls back nothing unless that block passed `requires_new: true`. Do not rescue `ActiveRecord::StatementInvalid` inside a transaction and continue; restart the whole transaction.
- Rails 8 puts Solid Queue on a separate database by default, so an enqueue is not part of the application transaction. Set `enqueue_after_transaction_commit = true` on the job or `ApplicationJob` when a job must wait for the commit; use durable coordination when delivery must survive a process crash.
- Make jobs safe to run twice. Record arguments travel as GlobalID and are reloaded at run time: handle a deleted record.
- Rails 8.1: `ActiveJob::Continuable` splits a job into `step`s that resume after a restart; an interrupted step reruns, so advance its cursor and keep it idempotent. `has_many :posts, deprecated: true` reports remaining uses before removal.

## Example

A value record that converts at the boundary and validates in one place:

```ruby
# frozen_string_literal: true

RetryPolicy = Data.define(:attempts, :backoff) do
  def self.from_env(env = ENV)
    new(
      # fetch: an unset variable is a KeyError, not a nil that fails later
      # base 10: "3x" raises and "010" is ten, not octal eight
      attempts: Integer(env.fetch("RETRY_ATTEMPTS"), 10),
      backoff: Float(env.fetch("RETRY_BACKOFF", "0.5"))
    )
  end

  def initialize(attempts:, backoff:)
    raise ArgumentError, "attempts must be positive" unless attempts.positive?

    super(attempts:, backoff:)
  end
end
```

`initialize` receives keywords even for positional `new` calls, so the check covers both.

## Checklist

- Features used are within the project's declared Ruby, Bundler and Rails minimum; no version or configuration file changed without a request.
- No `rescue nil`, rescue modifier, `rescue Exception`, `Timeout.timeout` used in place of the operation's own limits for I/O, `JSON.load` or `unsafe_load` on untrusted data.
- No new gem, callback or linter suppression that the task did not need.
- Transaction failure, constraint, commit timing and duplicate job execution are covered.
- Checks run through `bundle exec`, binstubs or `bin/ci` with the existing Minitest or RSpec setup.

## References

- Ruby [releases](https://www.ruby-lang.org/en/downloads/releases/) and [branches](https://www.ruby-lang.org/en/downloads/branches/)
- Ruby release notes: [4.1.0-preview1](https://www.ruby-lang.org/en/news/2026/10/12/ruby-4-1-0-preview1-released/), [4.0.0](https://www.ruby-lang.org/en/news/2025/12/25/ruby-4-0-0-released/), [3.4.0](https://www.ruby-lang.org/en/news/2024/12/25/ruby-3-4-0-released/), [3.3.0](https://www.ruby-lang.org/en/news/2023/12/25/ruby-3-3-0-released/), [3.2.0](https://www.ruby-lang.org/en/news/2022/12/25/ruby-3-2-0-released/)
- Ruby 4.0 docs: [Data](https://docs.ruby-lang.org/en/4.0/Data.html), [Kernel#Integer](https://docs.ruby-lang.org/en/4.0/Kernel.html), [Proc](https://docs.ruby-lang.org/en/4.0/Proc.html), [Hash](https://docs.ruby-lang.org/en/4.0/Hash.html), [Timeout](https://docs.ruby-lang.org/en/4.0/Timeout.html), [Net::HTTP](https://docs.ruby-lang.org/en/4.0/Net/HTTP.html), [JSON](https://docs.ruby-lang.org/en/4.0/JSON.html), [JSON::Coder](https://docs.ruby-lang.org/en/4.0/JSON/Coder.html), [Psych](https://docs.ruby-lang.org/en/4.0/Psych.html)
- [Keyword argument delegation](https://www.ruby-lang.org/en/news/2019/12/12/separation-of-positional-and-keyword-arguments-in-ruby-3-0/)
- [Upgrading to RubyGems/Bundler 4](https://blog.rubygems.org/2025/12/03/upgrade-to-rubygems-bundler-4.html)
- [Ruby Style Guide](https://rubystyle.guide/); RuboCop [Style](https://docs.rubocop.org/rubocop/latest/cops_style.html), [Lint](https://docs.rubocop.org/rubocop/latest/cops_lint.html), [Security](https://docs.rubocop.org/rubocop/latest/cops_security.html)
- Style guides: [Shopify](https://ruby-style-guide.shopify.dev/), [GitLab](https://docs.gitlab.com/development/backend/ruby_style_guide/), [37signals](https://github.com/basecamp/fizzy/blob/main/STYLE.md), [thoughtbot](https://raw.githubusercontent.com/thoughtbot/guides/main/general/README.md)
- Jean Boussier: [thread safety](https://byroot.github.io/ruby/performance/2025/01/29/so-you-want-to-remove-the-gvl.html), [I/O-bound apps](https://byroot.github.io/ruby/performance/2025/01/23/the-mythical-io-bound-rails-app.html), [JSON API](https://byroot.github.io/ruby/json/2025/08/02/whats-wrong-with-the-json-gem-api.html)
- Sandi Metz, [The Wrong Abstraction](https://sandimetz.com/blog/2016/1/20/the-wrong-abstraction)
- [rubocop-claude](https://www.ruby-toolbox.com/projects/rubocop-claude) and [Planet Argon on agentic coding](https://blog.planetargon.com/blog/entries/when-agentic-coding-goes-off-the-rails)
- Rails: [releases](https://rubyonrails.org/category/releases), [maintenance policy](https://rubyonrails.org/maintenance), [8.1 release](https://rubyonrails.org/2025/10/22/rails-8-1), [Parameters](https://api.rubyonrails.org/classes/ActionController/Parameters.html), [transactions](https://api.rubyonrails.org/classes/ActiveRecord/Transactions/ClassMethods.html), [Active Job](https://guides.rubyonrails.org/active_job_basics.html)
