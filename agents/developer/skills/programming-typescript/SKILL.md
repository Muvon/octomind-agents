---
name: programming-typescript
title: "TypeScript Best Practices: Types, tsconfig, Async"
description: "TypeScript best practices: types that match runtime guarantees, tsconfig and toolchain setup, async failures. Use when writing or reviewing TypeScript."
license: Apache-2.0
compatibility: "Requires Node.js and a package manager (npm/pnpm/yarn)."
capabilities: programming-nodejs
rules:
  - match((?i)(^|\b(please|you|lets|let's|to|and|then)\s+)(implement|refactor)\w*\b|\b(compil(e|es|ed|er|ing|ation)|build\s+(error|fail\w*|break\w*)|panic\w*|stack\s*trace|traceback|segfault|unit\s+tests?|(fix|debug)\s+(the\s+|this\s+|a\s+)?(bug|build|crash|error|test|failure)s?|write\s+(a\s+|the\s+)?(function|test|module|class|method|struct)|add\s+(a\s+|an\s+)?(function|method|endpoint|field|test)|\w+\.(ts|tsx|mts|cts))\b) file(tsconfig.json)
  - content(typescript)
---

## Overview

Write types that state what the program guarantees at run time, and keep the places where a type can be wrong few and visible. As of 2026-12: TypeScript 7.0, the native compiler written in Go, is the stable release (announced 2026-07-08; npm `latest` is 7.0.2). TypeScript 7.1 is a release candidate (2026-12-04), not stable. TypeScript 6.0 (2026-03-23; latest patch 6.0.3) is the last line built on the JavaScript compiler, and tools that need the old compiler API still run on it. Before using a feature, read the installed compiler version, the `tsconfig.json` chain including `extends`, and the runtime targets. A newer installed toolchain does not authorize raising the minimum version, changing compiler options, or migrating a dependency.

## Mental model

- Types are erased. TypeScript does not validate JSON or install runtime APIs: `target` and `lib` describe the runtime and add no polyfill. `readonly` and `as const` restrict the compiler only; a mutable alias can still change the object.
- The type system is unsound on purpose: provable correctness is a stated non-goal. `any`, `as`, `!`, index access, and unvalidated input are where a type can claim what the value does not have.
- Types are structural and open. A value of type `T` can carry extra properties, so `for...in` and `Object.entries` give `string` keys. Do not assert them to `keyof T`; use a `Map` when keys must be typed.

## What each version allows

Use a feature only when the project's minimum version has it.

- 4.9: `satisfies`.
- 5.0: `const` type parameters, so callers need no `as const`; `verbatimModuleSyntax`; `moduleResolution: bundler`.
- 5.2: `using` declarations. The runtime must provide `Symbol.dispose` or a polyfill.
- 5.4: `NoInfer<T>`, for a parameter that must not widen the inferred `T`.
- 5.5: inferred type predicates, so `.filter(x => x !== undefined)` narrows without a hand-written `x is T`; `isolatedDeclarations`; `${configDir}`.
- 5.6: a condition that is always truthy or always nullish is an error; `noUncheckedSideEffectImports`.
- 5.7: `rewriteRelativeImportExtensions`; `es2024` target and lib; typed arrays are generic over their buffer type.
- 5.8: `erasableSyntaxOnly`; `module: node18`; `require()` of ES modules under `module: nodenext`.
- 5.9: `import defer`; `module: node20`, which stays fixed and implies `target: es2023`, while `nodenext` keeps moving.
- 6.0 defaults: `strict: true`, `module: esnext`, a floating `target` (`es2025` in 6.0), `types: []`, `rootDir` at the config directory, `noUncheckedSideEffectImports: true`.
- 6.0 deprecations: `target: es5`, `downlevelIteration`, `moduleResolution: node10` and `classic`, AMD, UMD and SystemJS output, `baseUrl`, `esModuleInterop: false`, `alwaysStrict: false`, namespaces declared with the `module` keyword, and `import ... assert` (write `with`). `outFile` is removed. `tsc path/to/file.ts` is an error in a directory that has a `tsconfig.json`; run the project.
- 6.0 additions: package.json `imports` keys that start with `#/`; `es2025` target and lib; `Temporal` and `Map.prototype.getOrInsert` types under `lib: esnext`.
- 7.0: everything deprecated in 6.0 is a hard error. `ignoreDeprecations: "6.0"` silences them on 6.0 only. There is no stable programmatic API. Type checking runs in parallel; leave `--checkers` (default 4) as the project set it, because another count can surface order-dependent results. Template literal inference splits a string by code point, not by UTF-16 unit.
- 7.1 (release candidate): a new API under `typescript/sync` and `typescript/async`, `es2026` target and lib, import attributes on ambient module declarations.

## Toolchain and configuration

- Keep a side-by-side 6.0 setup when the repository has one. TypeScript 7.0 ships no compiler API; typescript-eslint supports TypeScript `>=4.8.4 <6.1.0`; as of the 7.0 announcement, Vue, Svelte, Astro, MDX, and Angular template checks still rely on 6.0; check the project's tooling. The documented layout aliases `typescript` to `npm:@typescript/typescript6` (binary `tsc6`) and installs 7 under a second alias that provides `tsc`. Do not collapse the aliases or invent a fallback compiler.
- Under the 6.0 defaults, list global type packages (`"types": ["node"]`) and set `rootDir` when sources sit below the config directory. Missing globals or output under `dist/src` come from these defaults.
- Replace `baseUrl` by writing `paths` targets relative to the config file. `paths` changes type resolution and never the emitted import, so a published library must not depend on it. Package.json `imports` is the standard replacement.
- Choose module settings by what loads the output. Node: `module: nodenext`, or pinned `node18` or `node20`. A bundler: `module: preserve` or `esnext` with `moduleResolution: bundler`. A library: a Node mode even when its users bundle, because `bundler` resolution accepts extensionless imports that fail in Node; set `target` to the lowest runtime supported.
- When Node runs `.ts` files by type stripping, enable `erasableSyntaxOnly`, `verbatimModuleSyntax`, and `rewriteRelativeImportExtensions`, and import with the `.ts` extension. Stripping rejects `enum`, namespaces with runtime code, parameter properties, and `import =`. It ignores `tsconfig.json`, so `paths` fail. It does no type checking and refuses `.tsx` and files under `node_modules`.
- `noUncheckedIndexedAccess` and `exactOptionalPropertyTypes` are not part of `strict`; `tsc --init` writes both since 5.9. Add them only when the task covers compiler settings.
- Do not add `skipLibCheck` to hide an error: it hides conflicts between declaration files.
- Keep `strict` enabled, and do not set any option in its family (`noImplicitAny`, `strictNullChecks`, `useUnknownInCatchVariables`) to `false`.

## Types

- Accept `unknown` for untrusted values, and validate shape and domain before building an internal value. `JSON.parse` returns `any`; assign its result to `unknown`. Use the project's schema library for complex input, not for a three-field check.
- Model state as a discriminated union, not as optional fields plus flags. End a `switch` over it with an assignment to `never`, so a new variant fails to compile. A `default` that returns or throws a generic value hides it; only a `default` that assigns to `never` is safe.
- `as` is a downcast that silences an error, and `!` adds no runtime check. Narrow with a guard, or throw. Use `satisfies` to check an expression against a type and keep its inferred type; annotate when the wider type is the contract.
- A type parameter relates two positions, so it appears at least twice, counting the return type. `parse<T>(text: string): T` is an assertion in disguise: return `unknown`. Infer the element, `<T>(items: T[])`, not the container, `<A extends unknown[]>(items: A)`.
- Prefer one signature with a union or an optional parameter over overloads that differ in one position. Type a callback whose result is ignored as returning `void`, not `any`.
- Compose object types with `interface ... extends`, not `&`: property conflicts are reported and the relation is cached. Use `type` for unions, tuples, and mapped types.
- Annotate the return type of exported functions and let locals infer. Declaration output stays small, and `isolatedDeclarations` requires it. Give a long conditional type its own alias so the checker can cache it.
- In new code, prefer a union of literals or an `as const` object with a derived union over an `enum`: it is plain JavaScript and survives type stripping. Leave existing enums alone.
- Use `import type` for dependencies that are erased at run time. Keep a side-effect import (`import "./setup"`) when it is required.
- `{}` means any value except `null` and `undefined`, not an empty object.
- Fix the type before reaching for a suppression. If one must stay, use `@ts-expect-error` with a description, not `@ts-ignore`.

## Async work and failures

- Await, return, or attach a handler to every promise. An `async` callback passed to `map` or `forEach` produces promises that nothing awaits: collect them with `Promise.all`. `Promise.all` rejects on the first failure and does not cancel the rest; use `allSettled` only when the caller handles each outcome.
- Inside `try`, write `return await promise`, so the `catch` sees the rejection.
- A caught value is `unknown` under `strict`. Narrow it with `instanceof Error` before reading properties. Throw only `Error` objects, and attach `cause` when wrapping one.
- Follow the module's existing contract: thrown errors or a result union. Pass the caller's cancellation signal and deadline into I/O.
- Recover only when the alternative is valid for the operation. A failed request or a malformed payload is never a successful empty collection. Retry only identified transient failures and idempotent operations, with a bound.

## Defaults of generated code to undo

Reviewers report these in machine-written TypeScript.

- `any`, `as any`, and `!` added to make an error go away. Agent-written pull requests add `any` about nine times as often as human ones. Fix the type where it is declared, or narrow with a guard.
- A whole function wrapped in `try`/`catch` that logs and returns a generic failure. Catch only what this code can handle; let the rest reach the layer that tells failures apart.
- Compatibility shims, fallback parsing, and two-format branches for code that has no consumers yet. Write the one current format.
- Runtime validation of a value whose type is already known. Validate once at the boundary and rely on the type inside.
- A `@param` tag that repeats the name and type the signature already gives.
- A hand-written job the platform already does. Deep-copy with `structuredClone`, not a JSON round trip or a field-by-field clone that rebuilds each `Map` and `Date`.
- About 94% of the compilation errors in LLM-generated TypeScript are type errors, not syntax errors. Run the project's type check before reporting the work as done.

## Example

A closed set without an `enum`, and a boundary check without an assertion:

```typescript
// A const object is plain JavaScript, so it runs under type stripping.
export const Role = { Admin: "admin", Member: "member" } as const;
export type Role = (typeof Role)[keyof typeof Role];

// satisfies keeps the literal keys and fails to compile when a Role is missing.
const seatLimit = { admin: 5, member: 50 } satisfies Record<Role, number>;

export function parseRole(value: unknown): Role {
  const role = Object.values(Role).find((known) => known === value);
  if (role === undefined) {
    // Throwing keeps an unknown role from becoming a default one.
    throw new TypeError(`Unknown role: ${String(value)}`);
  }
  return role;
}
```

## Checklist

- Minimum TypeScript version, `tsconfig` chain, and module mode are confirmed. No version or setting changed without a request.
- No new `any`, `as`, `!`, `@ts-ignore`, or `skipLibCheck` silences an error.
- External data enters as `unknown` and is validated once. Unions are handled exhaustively.
- Exported functions have explicit return types. Each type parameter relates two positions. Syntax is erasable where the project strips types.
- Every promise is awaited, returned, or handled. No failure becomes an empty result.
- Run the existing type-check, lint, and test scripts when execution is authorized. Report skipped checks.

## References

- [Announcing TypeScript 7.0](https://devblogs.microsoft.com/typescript/announcing-typescript-7-0/) and [7.1 RC](https://devblogs.microsoft.com/typescript/announcing-typescript-7-1-rc/)
- [TypeScript 6.0 release notes](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-6-0.html); earlier notes: [5.9](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-5-9.html), [5.8](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-5-8.html), [5.7](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-5-7.html), [5.6](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-5-6.html), [5.5](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-5-5.html), [5.4](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-5-4.html), [5.2](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-5-2.html), [5.0](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-5-0.html), [4.9](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-4-9.html)
- [Choosing compiler options](https://www.typescriptlang.org/docs/handbook/modules/guides/choosing-compiler-options.html), [module resolution reference](https://www.typescriptlang.org/docs/handbook/modules/reference.html), [TSConfig reference](https://www.typescriptlang.org/tsconfig/)
- [Node.js type stripping](https://nodejs.org/api/typescript.html)
- [TypeScript performance wiki](https://github.com/microsoft/TypeScript/wiki/Performance), [design goals](https://github.com/microsoft/TypeScript/wiki/TypeScript-Design-Goals), [FAQ](https://github.com/microsoft/TypeScript/wiki/FAQ)
- Handbook: [generic function guidelines](https://www.typescriptlang.org/docs/handbook/2/functions.html), [exhaustiveness checking](https://www.typescriptlang.org/docs/handbook/2/narrowing.html), [objects vs enums](https://www.typescriptlang.org/docs/handbook/enums.html), [declaration do's and don'ts](https://www.typescriptlang.org/docs/handbook/declaration-files/do-s-and-don-ts.html)
- typescript-eslint: [supported versions](https://typescript-eslint.io/users/dependency-versions/), [no-floating-promises](https://typescript-eslint.io/rules/no-floating-promises/), [no-unnecessary-type-parameters](https://typescript-eslint.io/rules/no-unnecessary-type-parameters/), [switch-exhaustiveness-check](https://typescript-eslint.io/rules/switch-exhaustiveness-check/), [return-await](https://typescript-eslint.io/rules/return-await/), [only-throw-error](https://typescript-eslint.io/rules/only-throw-error/), [ban-ts-comment](https://typescript-eslint.io/rules/ban-ts-comment/)
- [Google TypeScript style guide](https://google.github.io/styleguide/tsguide.html), [unicorn prefer-structured-clone](https://github.com/sindresorhus/eslint-plugin-unicorn/blob/main/docs/rules/prefer-structured-clone.md), [Claude prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices), [Effective TypeScript: iterating over objects](https://effectivetypescript.com/2020/05/26/iterate-objects/), [Total TypeScript: TSConfig cheat sheet](https://www.totaltypescript.com/tsconfig-cheat-sheet), [Ultracite: type escape hatches](https://www.ultracite.ai/research/type-escape-hatches)
- Generated code: [Mining Type Constructs Using Patterns in AI-Generated Code](https://arxiv.org/html/2602.17955v2), [Type-Constrained Code Generation with Language Models](https://arxiv.org/pdf/2504.09246), [VS Code issue 269213](https://github.com/microsoft/vscode/issues/269213), [Mistakes Coding Agents Make Frequently](https://www.solberg.is/common-llm-mistakes), [Writing TypeScript with AI](https://sjer.red/blog/2025/writing-typescript-with-ai/)
