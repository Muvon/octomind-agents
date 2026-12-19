---
name: programming-php
title: "PHP Best Practices: Types, Composer and Analysis"
description: "Writes and reviews typed PHP in Composer projects: runtime compatibility, PHP 8.5 pipes, PHP 8.6 partial function application, and migration checks."
license: Apache-2.0
compatibility: "PHP 8.2+ and Composer. Newer features require the corresponding PHP version and compatible tooling."
rules:
  - match((?i)(^|\b(please|you|lets|let's|to|and|then)\s+)(implement|refactor)\w*\b|\b(compil(e|es|ed|er|ing|ation)|build\s+(error|fail\w*|break\w*)|panic\w*|stack\s*trace|traceback|segfault|unit\s+tests?|(fix|debug)\s+(the\s+|this\s+|a\s+)?(bug|build|crash|error|test|failure)s?|write\s+(a\s+|the\s+)?(function|test|module|class|method|struct)|add\s+(a\s+|an\s+)?(function|method|endpoint|field|test)|\w+\.(php))\b) file(composer.json)
  - content(php)
---

## Overview

Write typed PHP that runs on the project's minimum runtime, validates input at its boundaries, and passes the project's analyzer and tests. Preserve project conventions except for the brace rule below.

## Mental model

Types describe values; validation checks inputs; constructors and mutations enforce business invariants. A PHPDoc type is a claim the analyzer trusts, not a runtime check.

## Runtime

- As of 2026-12: PHP 8.6.0 (GA 2026-11-19) is current; latest patches are 8.5.13, 8.4.28, 8.3.37, 8.2.36. On 2026-12-31, 8.2 reaches end of life and 8.4 leaves active support. Tooling: Composer 2.11.3, PHPStan 2.4.0 (PHP 8.6 support since 2.3.6), PHPUnit 13 (needs PHP 8.4; 12 needs 8.3), PER Coding Style 3.0. Use the project branch's latest patch, not this snapshot.
- A newer toolchain does not authorize raising the project's minimum version or changing project settings. Find the minimum runtime in Composer `require.php`, `config.platform`, CI and deployment, and match syntax, extensions, dependencies and analyzer settings to it. A runtime version check cannot hide newer syntax from an older parser.
- For a version-sensitive edit, read the release notes, migration guide and manual, not recall; an accepted RFC does not prove availability. Test unfamiliar syntax with `php -l` on the target interpreter, and report when only documentation was checked.
- `config.platform` fakes platform versions for dependency resolution; verify with `composer check-platform-reqs` in the target environment. PHPStan infers `phpVersion` from `config.platform.php`, and Rector's empty `->withPhpSets()` reads `composer.json`: don't give either a higher version.

## Features by minimum version

Read the migration guide of every version an upgrade crosses.

| PHP | Available | Deprecated or changed |
|-----|-----------|-----------------------|
| 8.2 | | Dynamic properties: declare the property. `"${var}"`: write `"{$var}"`. |
| 8.3 | Typed class constants; `#[\Override]` on methods (a removed parent method becomes a compile error); `json_validate()` | `get_class()` without arguments. |
| 8.4 | Property hooks; `public private(set)`; `array_find()` (use `array_find_key()` to tell a matched `null` from no match), `array_find_key()`, `array_any()`, `array_all()`; `new Foo()->method()`; `mb_trim()`; `BcMath\Number`; lazy objects (leave them to the framework) | Implicit nullability: write `?T $x = null`. `E_USER_ERROR` in `trigger_error()`. |
| 8.5 | `\|>` pipe; `clone($object, ['property' => $value])`; `#[\NoDiscard]` with `(void)`; static closures and first-class callables in constant expressions; `array_first()`, `array_last()`; `Uri\Rfc3986\Uri`, `Uri\WhatWg\Url`; `#[\Override]` on properties | Casts `(integer)`, `(boolean)`, `(double)`, `(binary)`; backticks; `null` as an array offset or in `array_key_exists()`; `__sleep()` and `__wakeup()` (use `__serialize()`, `__unserialize()`). `disable_classes` is removed. |
| 8.6 | Partial function application; `Time\Duration` for timeouts (no calendar units); `clamp()`; `SortDirection`; readonly property defaults (the constructor cannot reassign them); `#[\Override]` on class constants and enum cases; `StreamErrorMode::Exception` | `return` in `finally`; returning a value from `__construct()`; `is_double()`, `is_long()`, `is_integer()`, `doubleval()`; `spl_object_hash()` (use `spl_object_id()`); `mb_ereg()`, `mb_split()` (use PCRE with `u`); `strcoll()`, `SORT_LOCALE_STRING` (use `Collator`); objects passed to `array_walk()` or `http_build_query()`. `trim()` also strips `\f`; `fclose()`, `file_put_contents()` and `copy()` return `false` when flush or close fails; sessions default to strict mode, HttpOnly and SameSite=Lax. |

Limits:

- A hooked property (8.4) cannot be readonly. `$this->items[] = $x` fails on a backed property with a `set` hook: assign the whole array.
- Pipe (8.5): the right side takes one parameter, not by reference. Parenthesize an arrow function.
- Constant-expression closures (8.5) must be `static function` and capture nothing; arrow functions are rejected.
- Clone-with (8.5) applies overrides after `__clone()`, respects visibility and can set readonly properties. The copy is shallow and no constructor runs: recheck invariants.
- `array_first()` and `array_last()` return `null` for an empty array, the same as a stored `null`.
- Parsing a URL does not authorize its destination.

### Partial function application (PHP 8.6+)

A call with a placeholder returns a `Closure` instead of calling the function: `array_filter($versions, version_compare(?, '8.6', '>='))`, `$status |> str_replace('-', '_', ?)`.

- `?` stands for one argument; that closure parameter is required even when the original has a default. `...` stands for all remaining parameters, keeps defaults and variadics, and comes once, last. Without `...` the closure ignores extra arguments.
- A named placeholder `subject: ?` follows positional arguments; closure parameters take the order in which named placeholders are written.
- Provided arguments are evaluated once, when the closure is created; an arrow function re-evaluates its body per call.
- Placeholders cannot be combined with `new`, `?->`, argument unpacking, or scope-reading functions such as `compact()`.
- On 8.5 and earlier keep an arrow function.

## Style and design

- Place function, method, and closure opening braces on the final signature line: `function name(): void {`. For multiline signatures, place the brace after the closing parenthesis and any return type. This overrides PER and PSR-12 brace placement.
- Follow other repository formatting rules; without a standard, use PER Coding Style 3.0 with this brace exception.
- Return a class, not an associative array, for a record with known fields. Declare an immutable value object with constructor promotion and `readonly` properties, not separate property declarations assigned in the constructor body.
- Separate calculation from I/O: compute in a function that takes values and returns values, and read, query and print in its caller.
- Declare a class `final` when an interface covers its public API; extend by composition. Check ORM proxy and test-double requirements before adding `final`, readonly properties or hooks.
- Preserve framework, ORM and PSR-4 conventions. Don't add layers, repository wrappers or a message bus for simple CRUD.
- Workers that stay in memory (Laravel Octane, FrankenPHP worker mode, Symfony Messenger) reuse services and static state across requests. Don't inject the request or container into a long-lived object or keep request data in statics; reset a stateful Symfony service through `ResetInterface`.
- Use `DateTimeImmutable`. For a future local-time event, store the timezone identifier (`America/Montreal`) with the timestamp: a UTC offset cannot give the local time months later.

## Types and analysis

- Use `declare(strict_types=1);` in new files; assess coercion changes before adding it to existing ones. It follows the calling file, covers scalar declarations only, and does not validate external data.
- Declare native types. Add PHPDoc only for what they cannot express: `list<User>`, `non-empty-string`, array shapes, generics. Don't repeat the native signature in PHPDoc.
- Inline `@var` is a last resort: PHPStan trusts it unchecked. Fix the type at its source, or narrow with `assert($x instanceof Foo)` or a helper annotated `@phpstan-assert`.
- Keep the project's PHPStan level. From level 9 an explicit `mixed` can only be passed on, and level 10 includes implicit `mixed`: narrow instead of casting.
- Suppress one finding with `// @phpstan-ignore <identifier> (reason)`, keep an existing `@phpstan-ignore-line` unless the project's config disallows it. Don't regenerate the baseline to hide errors in new code.
- Named arguments make parameter names public API; a library can forbid them with `@no-named-arguments`.
- Enforce invariants at construction and mutation: an `int` is not necessarily positive. Use integer minor units or decimal arithmetic for money. Readonly is shallow.
- Check the scalar type before `tryFrom()`; use `from()` when an invalid value should throw. Don't hide unhandled enum cases behind a `match` default.
- Use `===` and `in_array(..., true)`. Prefer an explicit check such as `$list === []` over `empty()` in new code; leave existing uses alone. `isset()` and `??` treat `null` as missing; use `array_key_exists()` when that matters.

## Dependencies and tests

- Commit `composer.lock` for applications and libraries. Library users do not get its locked versions, so also run CI with `composer update` and `composer update --prefer-lowest`.
- Use `^` constraints in library code. Preserve existing constraints unless an upgrade is requested; `composer update vendor/package` keeps every other locked version.
- Composer blocks versions with security advisories or malware flags during `update` and `require` by default (`config.policy`; `config.audit` is deprecated). Report a blocked package; don't disable the policy or add an ignore.
- PHPUnit 12 removed doc-comment annotations: write `#[DataProvider('rows')]` and `#[Test]`, with `public static` data providers. Use `createStub()` to isolate a dependency and `createMock()` only to verify a call; expectations on a stub no longer work.

## Boundaries and errors

- Decode JSON with `JSON_THROW_ON_ERROR`, then validate shape and values; don't cast malformed input into plausible data. Never pass untrusted input to `unserialize()`, whatever `allowed_classes` is.
- Preserve established exception and result conventions. Catch specific failures, keep the cause, and catch `Throwable` only at execution boundaries.
- Bind SQL values; allowlist identifiers and sort directions. Use transactions, constraints and locking for related writes. Don't edit applied migrations.
- In `$_FILES`, `name`, `full_path` and `type` come from the client: don't build the stored path from them or trust the type.
- Make retried mutations idempotent. Authorize separately from validation, escape output for its destination, use password hashing APIs and cryptographic random tokens, and keep secrets out of logs.

## Defaults of generated code to undo

Reported patterns in machine-generated PHP:

- A nullable return used as if never `null`, decoded JSON treated as a typed array without a check, a call to a method that exists only in another library. Narrow before use; confirm the method in the installed package.
- Deprecated framework methods or syntax. Check the installed version's documentation.
- `catch (Throwable)` that hides a failure, a 200-line controller action, a query inside a loop. Rethrow, log or handle in every catch; move business logic out of the controller; query once.
- Injection and upload flaws: in one study 26% of 2,500 GPT-4-generated PHP sites were exploitable and upload code was insecure 78% of the time. Bind, escape and validate uploads in every script, including throwaway ones.
- Unused variables and nested `if` blocks left after rounds of fixes, placeholder bodies. Remove them.

## Example

Decode a payload into a typed object without coercion (`Order` has typed promoted properties; `Status` is a string-backed enum):

```php
<?php

declare(strict_types=1);

function decodeOrder(string $json): Order {
    $data = json_decode($json, true, 16, JSON_THROW_ON_ERROR);

    if (!is_array($data) || !is_int($data['id'] ?? null) || !is_string($data['status'] ?? null)) {
        throw new InvalidArgumentException('Order needs an integer id and a string status.');
    }

    // from() throws on an unknown status.
    return new Order($data['id'], Status::from($data['status']));
}
```

`{"id":"7","status":"open"}` is rejected: the string id is not cast.

## Checklist

- [ ] Syntax, dependencies and analyzer targets match the project's minimum version; no project setting was raised.
- [ ] Braces follow the same-line rule.
- [ ] No pattern from the generated-code list remains.
- [ ] PHPStan or Psalm and PHPUnit or Pest pass with the project's tooling; tests cover failure cases.
- [ ] Dependency changes pass `composer validate`, `composer check-platform-reqs` and `composer audit`. Report unexecuted checks; don't suppress findings or broadly update dependencies to make checks pass.

## References

- PHP: [supported versions](https://www.php.net/supported-versions.php); [8.6 release](https://www.php.net/releases/8.6/en.php), [migration](https://www.php.net/manual/en/migration86.php); [8.5 release](https://www.php.net/releases/8.5/en.php), [migration](https://www.php.net/manual/en/migration85.php); [8.4 release](https://www.php.net/releases/8.4/en.php), [migration](https://www.php.net/manual/en/migration84.php); [8.3 release](https://www.php.net/releases/8.3/en.php); [8.2 deprecations](https://www.php.net/manual/en/migration82.deprecated.php).
- Language: [partial application](https://www.php.net/manual/en/functions.partial-application.php), its [RFC](https://wiki.php.net/rfc/partial_function_application_v2), [pipe](https://www.php.net/manual/en/language.operators.functional.php), [constant-expression closures](https://wiki.php.net/rfc/closures_in_const_expr), [cloning](https://www.php.net/manual/en/language.oop5.cloning.php), [hooks](https://www.php.net/manual/en/language.oop5.property-hooks.php), [visibility](https://www.php.net/manual/en/language.oop5.visibility.php), [strict typing](https://www.php.net/manual/en/language.types.declarations.php), [unserialize](https://www.php.net/manual/en/function.unserialize.php), [uploads](https://www.php.net/manual/en/features.file-upload.post-method.php).
- PHPStan: [levels](https://phpstan.org/user-guide/rule-levels), [PHPDoc basics](https://phpstan.org/writing-php-code/phpdocs-basics), [types](https://phpstan.org/writing-php-code/phpdoc-types), [narrowing](https://phpstan.org/writing-php-code/narrowing-types), [ignoring errors](https://phpstan.org/user-guide/ignoring-errors), [baseline](https://phpstan.org/user-guide/baseline), [config](https://phpstan.org/config-reference). Rector: [set lists](https://getrector.com/documentation/set-lists).
- Composer: [basic usage](https://getcomposer.org/doc/01-basic-usage.md), [libraries](https://getcomposer.org/doc/02-libraries.md), [config](https://getcomposer.org/doc/06-config.md), [CLI](https://getcomposer.org/doc/03-cli.md), [versions](https://getcomposer.org/doc/articles/versions.md). PHPUnit: [version 12](https://phpunit.de/announcements/phpunit-12.html), [support](https://phpunit.de/supported-versions.html), [data providers](https://docs.phpunit.de/en/12.5/writing-tests-for-phpunit.html).
- Practice: [PER](https://www.php-fig.org/per/coding-style/), [Garfield](https://www.garfieldtech.com/blog/array-type-hint), [Pivetta](https://ocramius.github.io/blog/when-to-declare-classes-final/), [Noback](https://matthiasnoback.nl/2018/09/final-classes-by-default-why/), [Rethans](https://derickrethans.nl/storing-date-time-in-database.html), [Doctrine](https://www.doctrine-project.org/projects/doctrine-orm/en/current/reference/best-practices.html), [Symfony best practices](https://raw.githubusercontent.com/symfony/symfony-docs/7.3/best_practices.rst), [Octane](https://laravel.com/docs/13.x/octane), [FrankenPHP](https://frankenphp.dev/docs/worker/), [Messenger](https://symfony.com/doc/current/messenger.html), [symfony/ai](https://github.com/symfony/ai/blob/main/AGENTS.md).
- Generated code: [PHP security study](https://arxiv.org/abs/2404.14459), [Laravel AI docs](https://laravel.com/docs/13.x/ai), [gate order](https://dev.to/iamirondev/phpstan-first-the-gate-order-i-use-for-ai-written-php-code-5055), [Sloppy](https://github.com/Heyosseus/sloppy).
