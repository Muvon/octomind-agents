---
name: programming-svelte
title: "Svelte Best Practices: Runes and SvelteKit"
description: "Svelte 5 and SvelteKit best practices: runes, component contracts, request isolation, loading and mutations, upgrade traps. Use when writing Svelte apps."
license: Apache-2.0
compatibility: "Requires Node.js and a package manager."
capabilities: programming-nodejs svelte
rules:
  - match((?i)(^|\b(please|you|lets|let's|to|and|then)\s+)(implement|refactor)\w*\b|\b(compil(e|es|ed|er|ing|ation)|build\s+(error|fail\w*|break\w*)|panic\w*|stack\s*trace|traceback|segfault|unit\s+tests?|(fix|debug)\s+(the\s+|this\s+|a\s+)?(bug|build|crash|error|test|failure)s?|write\s+(a\s+|the\s+)?(function|test|module|class|method|struct)|add\s+(a\s+|an\s+)?(function|method|endpoint|field|test)|\w+\.(svelte))\b) file(svelte.config.js)
  - match((?i)(^|\b(please|you|lets|let's|to|and|then)\s+)(implement|refactor)\w*\b|\b(compil(e|es|ed|er|ing|ation)|build\s+(error|fail\w*|break\w*)|panic\w*|stack\s*trace|traceback|segfault|unit\s+tests?|(fix|debug)\s+(the\s+|this\s+|a\s+)?(bug|build|crash|error|test|failure)s?|write\s+(a\s+|the\s+)?(function|test|module|class|method|struct)|add\s+(a\s+|an\s+)?(function|method|endpoint|field|test)|\w+\.(svelte))\b) file(svelte.config.ts)
  - match((?i)(^|\b(please|you|lets|let's|to|and|then)\s+)(implement|refactor)\w*\b|\b(compil(e|es|ed|er|ing|ation)|build\s+(error|fail\w*|break\w*)|panic\w*|stack\s*trace|traceback|segfault|unit\s+tests?|(fix|debug)\s+(the\s+|this\s+|a\s+)?(bug|build|crash|error|test|failure)s?|write\s+(a\s+|the\s+)?(function|test|module|class|method|struct)|add\s+(a\s+|an\s+)?(function|method|endpoint|field|test)|\w+\.(svelte))\b) grep(svelte, package.json)
  - content(svelte)
---

## Overview

Write Svelte 5 components and SvelteKit applications with explicit reactive ownership and request-safe server boundaries. As of 2026-12: Svelte 5.60.2 and SvelteKit 3.5.0 are the current stable releases (both published 2026-12-04); SvelteKit 3.0 shipped on 2026-10-01. Before writing code, read the installed `svelte` and `@sveltejs/kit` versions, the adapter, experimental flags and whether components use runes. Use only what those versions allow. A newer toolchain does not authorize raising minimum versions, enabling experimental flags or changing project settings.

## Mental model

- A component's `<script>` runs once, at creation. A value computed from props or state keeps its first value unless declared with `$derived`.
- `$state` is a source. `$derived` is a calculation without side effects, recomputed when next read. `$effect` is an escape hatch that runs only in the browser, after the DOM updates.
- A derivation or effect depends on what it read synchronously in its last run, including through called functions; reads after `await` or in `setTimeout` are not tracked.
- On the server, module scope is shared by every request. The component tree, its context and `event.locals` belong to one request.

## Version gates

Use a feature only when the installed version is at or above its line.

Svelte:

- 5.3: `<svelte:boundary>` (5.53: also during server rendering). 5.9: function bindings, `bind:value={get, set}`.
- 5.16: `class` accepts objects and arrays; prefer it to the `class:` directive.
- 5.25: a `$derived` value can be reassigned.
- 5.29: attachments, `{@attach ...}`; prefer them to `use:` actions. `fromAction` converts a library's action.
- 5.36: `await` in `<script>`, `$derived` and markup, behind `compilerOptions.experimental.async`. Still experimental in 5.60.
- 5.40: `createContext`, typed and without keys; 5.57 adds its third `has` function and `SvelteMap.getOrInsert`.
- 5.56: declaration tags in markup, `{const area = w * h}`; `{@const}` is legacy from this version.

SvelteKit:

- 2.12: `$app/state`.
- 2.27: remote functions, behind `experimental.remoteFunctions`. Still experimental in 3.5.
- 2.63: explicit environment variables in `src/env.ts`, experimental until 3.0.
- 3.0: requires Node 22.17, TypeScript 6, Svelte 5.57.1, Vite 8.0.12 and `@sveltejs/vite-plugin-svelte` 7.
- 3.5: type generation supports TypeScript 7.1 and later; language-tools still calls its TypeScript 7 support experimental (2026-11-30).
- Security floor from advisories up to 2026-11-16: `svelte` 5.55.7, `@sveltejs/kit` 3.1.1, `@sveltejs/adapter-node` 5.5.8 (5.x) or 6.0.1, `devalue` 5.9.3. Report an older version; do not upgrade unasked.

## Reactivity and component contracts

- Declare `$state` only for values that a template, `$derived` or `$effect` reads. For a large object that is replaced, not mutated (an API response), use `$state.raw`.
- Compute with `$derived(expression)`; use `$derived.by(() => ...)` when the calculation needs statements. A derived object or array is not made deeply reactive.
- Treat every prop as changing. Anything computed from a prop, including a page's `data` or `page.params`, is `$derived`.
- Destructuring a `$state` object copies current values; destructuring `$props()` or a `$derived` declaration stays reactive.
- Do not mutate props. Report changes through callback props, or `$bindable` for a deliberate two-way API. A fallback value is not a state proxy, so mutating it updates nothing.
- Before writing `$effect`, look for its replacement: `$derived` for a computed value; the event handler for a reaction to user input; a function binding for linked inputs; `{@attach}` for DOM work or a third-party library; `<svelte:window>` and `<svelte:document>` for global listeners; `createSubscriber` for a source outside Svelte; `$inspect` for logging. An effect that holds a resource returns a teardown function. No `browser` check is needed: effects never run on the server.
- Class instances are not proxied, so put `$state` in class fields. `Map`, `Set`, `Date` and `URL` are not reactive. Use the `svelte/reactivity` classes for these when the value must be reactive.
- A `.svelte.ts` module cannot export state that is reassigned. Export an object whose properties change, or functions that read and write the value. Pass live state to a function, or into context, as a getter or an object.
- New code uses runes mode: `$props`, `onclick` and callback props, and snippets with `{@render}`, not `export let`, `on:`, `createEventDispatcher` or slots. `onclick` has no event modifiers; call `event.preventDefault()` in the handler. Leave working legacy components alone unless asked.
- Prefer a key on `{#each}`: a value that uniquely identifies the item, never the index. Do not destructure an item you bind to. `{#key}` destroys and recreates its content: use it for transitions, not to refresh values.
- A test file that uses runes needs `.svelte` in its name (`cart.svelte.test.ts`); wrap effects in `$effect.root` and call `flushSync()` before asserting.
- With `await` in components, a `pending` snippet on `<svelte:boundary>` covers the first load and `$effect.pending()` later work. Consecutive `$derived(await ...)` lines run in sequence; create the promises first, then await them.

## Defaults of generated code to undo

The Svelte team's analysis of generated code flags:

- State assigned inside `$effect`. Use `$derived`, or reassign a `$derived` on 5.25 and later.
- A function passed to `$derived`. Use `$derived.by`.
- Runes imported from `svelte`. Runes are globals; delete the import.
- Rune state read with a `$` prefix or changed through `.set()` or `.update()`. Read and assign it as a plain variable.
- `svelte/store` imported for new state. Use runes unless a library requires a store.
- `$app/stores`. On SvelteKit 2.12 and later, import from `$app/state` and read without `$`. Legacy `$:` statements do not see its changes.
- `bind:this` or a `use:` action for element setup. Use an attachment on 5.29 and later.
- `class:` directives. Use `class={{ active, disabled }}` on 5.16 and later.

## Request isolation and navigation

- Never keep per-user data in a module variable, whether rune, store or plain. Use `event.locals`, data returned from `load`, or context set in a layout.
- A `load` function returns its data and never writes it to a store or shared state.
- SvelteKit reuses page and layout components across navigation, so `onMount` does not run again. Use `afterNavigate`, and wrap content in `{#key page.url.pathname}` only when it must be recreated.
- Build internal links and `goto` targets with `resolve()` from `$app/paths`; the recommended ESLint config enforces it (`svelte/no-navigation-without-resolve`).

## Loading, mutations, and failures

- Secrets and database access belong in `+page.server.ts` and `+layout.server.ts`; what they return must be serializable. A universal `load` also runs in the browser: call its `fetch` argument, which reuses the server response during hydration.
- Do not rely on a layout `load` for authorization: it does not rerun on client-side navigation between child routes, and page `load` functions run concurrently with it. Check in the `handle` hook, or in each server `load` and action through a shared helper that reads `getRequestEvent().locals`.
- Start independent work before `await parent()`; awaiting the parent first creates a waterfall.
- Keep pending, empty, validation and unexpected-failure states distinct. A list that can be empty needs its own empty branch, including after `{:then}` of an `{#await}` block; do not render a bare header or table for it.
- Stream slow, non-essential data by returning its promise from a server `load` without awaiting it; a universal `load` does not stream. Attach a no-op `catch` to a promise that SvelteKit's `fetch` did not create, or an early rejection can crash the server. A streamed promise cannot call `setHeaders` or `redirect`. On adapters or proxies that buffer responses, streaming does nothing; the page renders after all promises resolve.
- `error()` and `redirect()` throw. Do not swallow them in a `catch`; test with `isHttpError` and `isRedirect`.
- Form actions return `fail(status, data)` for expected validation failures. `use:enhance` works only on `method="POST"` forms that target `+page.server` actions; a custom callback calls `update()` to keep the default reset and refresh. A relative `action="?/delete"` replaces the whole query string.
- Unknown errors reach users as a generic message. Shape them in `handleError`; do not copy the raw message into the response.
- Remote functions (experimental): each one is a public HTTP endpoint. Validate every argument with a Standard Schema and check the user inside the function. Prefer `form` to `command`: it works without JavaScript. After a mutation, refresh the affected queries inside the handler (`getPosts().refresh()`) so new data returns in the same request.

## SvelteKit 3 migration traps

- Upgrade to the latest 2.x, clear its deprecation warnings, then run `npx sv migrate sveltekit-3` and resolve the `@migration-task` comments.
- Configuration moves from `svelte.config.js` into the `sveltekit()` plugin options in `vite.config`. `tsconfig.json` extends `$app/tsconfig` and declares its own `include` and `exclude`.
- `$lib` becomes `#lib`, a `package.json` subpath import that needs file extensions. `$app/environment` becomes `$app/env`. `$env/*` is deprecated: declare variables in `src/env.ts` with `defineEnvVars` and import from `$app/env/private` or `$app/env/public`.
- A file with a `server` segment in its name, or any `server` directory outside `src/routes` and `static`, is server-only; SvelteKit 2 recognises only `src/lib/server` and `.server.` files.
- CSRF origin checking cannot be turned off; list other origins in `csrf.trustedOrigins`.
- `$app/stores` is removed. `page.url` is readonly; copy it with `new URL(page.url.href)` before changing it.
- `invalidateAll` is deprecated for `refreshAll`, which keeps `page.state`. `pushState` and `replaceState` are deprecated for `goto(url, { shallow: true, state })`.
- `base`, `assets` and `resolveRoute` are removed from `$app/paths`; use `resolve()` and `asset()`.
- `error(status, message, extra)` takes a string message. `redirect()` to an external URL needs `{ external: true }`. `json()` and `text()` are deprecated for `Response.json()` and `new Response()`.
- `handleError` receives every error, with a `kind` of `app`, `framework`, `validation` or `unknown`; pass the first two through.
- An enhanced form that posts to another page's action navigates there; call `update({ navigate: false })` to stay.

## Example

Optimistic UI with a reassigned `$derived` (Svelte 5.25 and later), not a `$state` copy plus an effect:

```svelte
<script lang="ts">
  type Post = { id: string; likes: number };
  let { post, like }: { post: Post; like: (id: string) => Promise<void> } = $props();

  // Follows post.likes when the parent updates it; a $state copy would go stale.
  let likes = $derived(post.likes);

  async function onclick() {
    likes += 1;
    try {
      await like(post.id);
    } catch {
      likes -= 1; // rejected by the server: undo
    }
  }
</script>

<button {onclick}>{likes} likes</button>
```

## Checklist

- Every feature used is at or below the installed Svelte and SvelteKit versions and enabled flags.
- No effect assigns state that `$derived` could compute; values computed from props or `data` are `$derived`; no prop is mutated.
- No per-user data sits in module scope; secrets stay in server-only modules; every server `load`, action, endpoint and remote function that touches protected data checks the user itself.
- Forms work without JavaScript; validation failures, unknown errors and rejected streamed promises each have a visible state.
- Run `npx sv check` (it needs `svelte-check` installed), the linter and focused tests when authorized; report what was not run.

## References

- Svelte: [best practices](https://svelte.dev/docs/svelte/best-practices), [$state](https://svelte.dev/docs/svelte/$state), [$derived](https://svelte.dev/docs/svelte/$derived), [$effect](https://svelte.dev/docs/svelte/$effect), [$props](https://svelte.dev/docs/svelte/$props), [attachments](https://svelte.dev/docs/svelte/@attach), [context](https://svelte.dev/docs/svelte/context), [await](https://svelte.dev/docs/svelte/await-expressions), [boundaries](https://svelte.dev/docs/svelte/svelte-boundary), [testing](https://svelte.dev/docs/svelte/testing), [migration](https://svelte.dev/docs/svelte/v5-migration-guide)
- SvelteKit: [state](https://svelte.dev/docs/kit/state-management), [load](https://svelte.dev/docs/kit/load), [actions](https://svelte.dev/docs/kit/form-actions), [errors](https://svelte.dev/docs/kit/errors), [remote functions](https://svelte.dev/docs/kit/remote-functions), [server-only modules](https://svelte.dev/docs/kit/server-only-modules), [SvelteKit 3 migration](https://svelte.dev/docs/kit/migrating-to-sveltekit-3)
- Releases: [Svelte changelog](https://github.com/sveltejs/svelte/blob/main/packages/svelte/CHANGELOG.md), [SvelteKit changelog](https://github.com/sveltejs/kit/blob/main/packages/kit/CHANGELOG.md), [language-tools](https://github.com/sveltejs/language-tools/releases), [security advisories](https://svelte.dev/blog/cves-affecting-the-svelte-ecosystem)
- Design notes: [asynchronous Svelte](https://github.com/sveltejs/svelte/discussions/15845), [remote functions](https://github.com/sveltejs/kit/discussions/13897)
- Generated code: [Svelte AI tools](https://svelte.dev/docs/mcp/overview), [their checks](https://github.com/sveltejs/ai-tools/tree/main/packages/mcp-server/src/mcp/autofixers/visitors), [ESLint rules](https://sveltejs.github.io/eslint-plugin-svelte/rules/)
