---
name: programming-nextjs
title: "Next.js Best Practices: App Router and Caching"
description: "Next.js best practices for the App Router: Cache Components, Server Functions, auth, self-hosting, upgrade breaks. Use for Next.js apps and upgrades."
license: Apache-2.0
compatibility: "Requires Node.js and a package manager."
capabilities: programming-nodejs
rules:
  - match((?i)(^|\b(please|you|lets|let's|to|and|then)\s+)(implement|refactor)\w*\b|\b(compil(e|es|ed|er|ing|ation)|build\s+(error|fail\w*|break\w*)|panic\w*|stack\s*trace|traceback|segfault|unit\s+tests?|(fix|debug)\s+(the\s+|this\s+|a\s+)?(bug|build|crash|error|test|failure)s?|write\s+(a\s+|the\s+)?(function|test|module|class|method|struct)|add\s+(a\s+|an\s+)?(function|method|endpoint|field|test)|\w+\.(tsx|jsx))\b) file(next.config.js)
  - match((?i)(^|\b(please|you|lets|let's|to|and|then)\s+)(implement|refactor)\w*\b|\b(compil(e|es|ed|er|ing|ation)|build\s+(error|fail\w*|break\w*)|panic\w*|stack\s*trace|traceback|segfault|unit\s+tests?|(fix|debug)\s+(the\s+|this\s+|a\s+)?(bug|build|crash|error|test|failure)s?|write\s+(a\s+|the\s+)?(function|test|module|class|method|struct)|add\s+(a\s+|an\s+)?(function|method|endpoint|field|test)|\w+\.(tsx|jsx))\b) file(next.config.mjs)
  - match((?i)(^|\b(please|you|lets|let's|to|and|then)\s+)(implement|refactor)\w*\b|\b(compil(e|es|ed|er|ing|ation)|build\s+(error|fail\w*|break\w*)|panic\w*|stack\s*trace|traceback|segfault|unit\s+tests?|(fix|debug)\s+(the\s+|this\s+|a\s+)?(bug|build|crash|error|test|failure)s?|write\s+(a\s+|the\s+)?(function|test|module|class|method|struct)|add\s+(a\s+|an\s+)?(function|method|endpoint|field|test)|\w+\.(tsx|jsx))\b) file(next.config.ts)
  - match((?i)(^|\b(please|you|lets|let's|to|and|then)\s+)(implement|refactor)\w*\b|\b(compil(e|es|ed|er|ing|ation)|build\s+(error|fail\w*|break\w*)|panic\w*|stack\s*trace|traceback|segfault|unit\s+tests?|(fix|debug)\s+(the\s+|this\s+|a\s+)?(bug|build|crash|error|test|failure)s?|write\s+(a\s+|the\s+)?(function|test|module|class|method|struct)|add\s+(a\s+|an\s+)?(function|method|endpoint|field|test)|\w+\.(tsx|jsx))\b) file(app/layout.tsx)
  - match((?i)(^|\b(please|you|lets|let's|to|and|then)\s+)(implement|refactor)\w*\b|\b(compil(e|es|ed|er|ing|ation)|build\s+(error|fail\w*|break\w*)|panic\w*|stack\s*trace|traceback|segfault|unit\s+tests?|(fix|debug)\s+(the\s+|this\s+|a\s+)?(bug|build|crash|error|test|failure)s?|write\s+(a\s+|the\s+)?(function|test|module|class|method|struct)|add\s+(a\s+|an\s+)?(function|method|endpoint|field|test)|\w+\.(tsx|jsx))\b) file(src/app/layout.tsx)
  - match((?i)(^|\b(please|you|lets|let's|to|and|then)\s+)(implement|refactor)\w*\b|\b(compil(e|es|ed|er|ing|ation)|build\s+(error|fail\w*|break\w*)|panic\w*|stack\s*trace|traceback|segfault|unit\s+tests?|(fix|debug)\s+(the\s+|this\s+|a\s+)?(bug|build|crash|error|test|failure)s?|write\s+(a\s+|the\s+)?(function|test|module|class|method|struct)|add\s+(a\s+|an\s+)?(function|method|endpoint|field|test)|\w+\.(tsx|jsx))\b) file(proxy.ts)
  - content(next.js)
  - content(nextjs)
  - match((?i)\bnext\s*\.?\s*js\b)
  - match((?i)\b(app\s+router|pages\s+router|server\s+actions?|cache\s+components?|turbopack|getServerSideProps|getStaticProps|react\s+server\s+components?)\b)
---

## Overview

Build and upgrade Next.js applications on the App Router. As of 2026-12: Next.js 16.5 (2026-12-02) is the latest stable minor; React 19.3 ships since 16.4. 16.x is Active LTS; 15.x gets security releases through 2027-01-31. Before changing code, read the installed `next` version, the router (`app/` or `pages/`), `next.config.*` and the hosting target.

A newer Next.js release does not authorize raising the project's minimum Next.js, Node.js or TypeScript version, or enabling flags such as `cacheComponents` or `reactCompiler`. Use what the installed version and config allow, and propose the rest.

Security releases come about monthly, plus out-of-band fixes. Latest: 2026-11-03 (16.4.5, 15.5.29); next: 2026-12-15 on 16.5.x. Keep the project patched.

## Mental model

Each piece of a route is either computed per request or cached. `next.config.*` decides which of two caching models applies:

- Cache Components (`cacheComponents: true`, paired with `partialPrefetching: true` since 16.3). Nothing is cached unless marked `'use cache'`. The rest renders at request time behind a Suspense boundary; cached and static parts form a prerendered shell. Default in Next.js 17; `create-next-app` turns it on since 16.4.
- The previous model (flag off): `fetch` options, `unstable_cache` and the route segment configs `dynamic`, `revalidate`, `fetchCache`.

Write for the model the project is on. With the flag on, a segment exporting one of those configs is an error, and enabling it is a migration: builds can fail on uncached data outside `<Suspense>`.

## What each version allows

- 15.5: `npx next typegen` for `PageProps`, `LayoutProps`, `RouteContext`
- 16.0 (2025-10-21): `cacheComponents`, `'use cache'`, `cacheLife`, `cacheTag`, `updateTag`, `refresh`, `proxy.ts`, stable `reactCompiler` option
- 16.1 (2025-12-18): Turbopack file system cache for `next dev` by default
- 16.2 (2026-03-18): Stable Adapter API; docs for the installed version in `node_modules/next/dist/docs/`
- 16.3 (2026-08-03): `partialPrefetching`; `catchError` from `next/error`; root params from `next/root-params`; `import.meta.glob`; file system cache for `next build` by default; TypeScript 7 for build type checks; `instant()` from `@next/playwright`
- 16.4 (2026-10-06): `ensureStatic`; `navigation()` and `prefetch()` from `next/cache`
- 16.5 (2026-12-02): `'use cache: remote'` entries reused across deploys; `next build --analyze`; `<Link prefetch="navigation">`

## Version 16 breaking changes

Check each when moving from 15 or earlier.

- Runtime: Node.js 20.9+ and TypeScript 5.1+ required; browsers Chrome/Edge/Firefox 111+, Safari 16.4+
- Bundler: Turbopack is the default; a custom `webpack` config fails `next build` unless you pass `--webpack` (or `--turbopack` to ignore it)
- Request APIs: `cookies()`, `headers()`, `draftMode()`, `params`, `searchParams` are async only
- Middleware: `middleware.ts` becomes `proxy.ts` exporting `proxy`, Node.js runtime only. Keep `middleware` for the edge runtime
- Caching: `revalidateTag(tag, profile)` needs a second argument (for example `'max'`)
- Removed: `next lint` (run ESLint or Biome directly; `next build` no longer lints), AMP, `serverRuntimeConfig`/`publicRuntimeConfig`, `experimental.ppr`, `experimental.dynamicIO`, `experimental.useCache`, the `First Load JS` build column
- Parallel routes: Every slot needs an explicit `default.js` or the build fails
- Images: `minimumCacheTTL` default 4 hours; `qualities` default `[75]` (other `q` values return 400); local IP optimization blocked; at most 3 redirects; `images.domains` deprecated in favor of `remotePatterns`; a local `src` with a query string needs `images.localPatterns.search`
- Scroll: No override of `scroll-behavior: smooth` on navigation; add `data-scroll-behavior="smooth"` to `<html>` to restore it

`npx @next/codemod@canary upgrade latest` does not migrate the async request APIs: run `npx @next/codemod@canary next-async-request-api .`, then `npx next typegen`. Do not enable React Compiler or Cache Components to complete an upgrade. A green build does not prove runtime behavior.

## Caching and rendering with Cache Components

- Put `'use cache'` on the async component or function whose output is reusable, with `cacheTag` for targeted invalidation. Call `cacheLife` in every cached scope: without it the `default` profile applies (stale 5 minutes, revalidate 15 minutes, no expiry), and a short-lived cache nested in such a scope fails the prerender.
- Request data (`cookies()`, `headers()`, `searchParams`) cannot be read in a cached scope or in a helper it calls. Read it outside and pass values in as arguments, which join the cache key. On a dynamically rendered route the error appears only when the route runs: `next build` passes and `next start` fails, so request the route.
- Arguments and return values must be serializable: class instances, functions, symbols and `URL` objects are rejected. `children` and Server Actions pass through when the cached function does not read them. A thrown error reaches the caller without its class or custom properties: return `{ ok: false, code }` for expected failures. `React.cache` values from outside the scope are not visible inside it.
- A component that reads request data must sit inside `<Suspense>`, with a fallback that fits the final layout (a skeleton, not a loading line); outside one it is a build error. Awaiting the session at the top of a layout holds `{children}` behind it. `new Date()` and `Math.random()` fail the prerender; call `await connection()` first when the value must differ per request.
- `'use cache: private'` may read `cookies()` when a session helper cannot take values as arguments; its result stays in the browser. `'use cache: remote'` uses a shared durable handler at the cost of a network lookup; skip it when keys are mostly unique per request.
- The default handler keeps entries in memory: serverless hosts usually lose them between requests, and every host on deploy. With a durable handler and a Turbopack build (16.5), a `'use cache: remote'` entry survives a deploy while the function's code, its imports, the Next.js version and the environment variables it reads are unchanged and it has not expired. Read variables by name: `process.env[key]` puts the build ID back in the key.
- `generateStaticParams` must return at least one param; without the export the route renders on every request. Remove `dynamicParams` and `runtime` exports. A Route Handler's `GET` cannot carry the directive; call a cached helper from it.
- Component state and form inputs persist across navigations; add resets where code relied on unmounting.
- `export const ensureStatic = 'navigation'` (16.4) fails the build when request-time rendering enters that page or layout. `await navigation()` or `await prefetch()` keeps expensive cached work out of earlier loading stages.
- After a mutation: `updateTag` when the user must see the change in the same response, `revalidateTag(tag, 'max')` when stale content is acceptable, `refresh()` when the view depends on uncached state. `redirect` throws: call it outside `try/catch`, after the revalidation calls.

## Server Functions, auth and data

- Every export of a `'use server'` file is reachable by a direct POST, even when nothing imports it, so export no helpers there. Authenticate and authorize inside each function: a page-level check does not cover the page's actions, and a Proxy `matcher` that excludes a path also skips Server Function calls on it.
- For a form that changes data, pass a Server Function to the form's `action` instead of adding a Route Handler and a client-side `fetch`.
- Let an unexpected error in a Server Component throw to the nearest `error.tsx`; do not catch it in the page to render a fallback or substitute empty data.
- Schema validation checks shape only. Accept an ID plus the change, re-read the row using the session, and check ownership. Return what the UI renders, not database records.
- Keep data access in `server-only` modules that check authorization and return minimal objects. Only that layer imports database packages and reads `process.env`; `'use server'` functions delegate to it.
- Do not gate access in a layout: layouts do not re-render on navigation, and returning `null` from one does not stop nested segments or Server Actions.
- In `proxy.ts`, read only the session cookie, with no database calls: it runs on every route, including prefetches, and without a `matcher` on static files too.
- The client sends Server Actions one at a time, so `Promise.all` over them does not parallelize. Do parallel work inside one action or a Server Component.
- Do not `fetch` the app's own Route Handlers from a Server Component; call the function directly.
- `after()` is best-effort: not retried, and lost when the server stops. Use a queue for email or payments.
- `forbidden()` and `unauthorized()` need `experimental.authInterrupts`. Set `experimental.serverActions.allowedOrigins` when a proxy or CDN changes the host.

## Self-hosting

- Several instances need the same `NEXT_SERVER_ACTIONS_ENCRYPTION_KEY` (else "Failed to find Server Action"), a `deploymentId` so version skew triggers a full reload, and one build shared by all containers.
- `revalidateTag` invalidates only the instance that ran it. Use a shared cache handler that implements `refreshTags()`.
- After a deploy, a client on the previous build can call an action ID that no longer exists: offer a retry.
- Streaming needs unbuffered proxies end to end; for nginx set `X-Accel-Buffering: no`.
- `NEXT_PUBLIC_` variables are inlined at `next build`; for one image promoted through environments, read the value on the server at request time.

## Other mechanics

- `reactCompiler: true` is stable, off by default, and adds build time via Babel.
- Bundle size: `next build --analyze` (16.5) reports from the production build.

## Defaults of generated code to undo

Next.js and Vercel report these for machine-written code.

- APIs from another version: older patterns where the project uses `'use cache'`, `connection()` or `forbidden()`, or 16.x APIs on an older release. Check the installed version against the list above and read `node_modules/next/dist/docs/` (16.2+) before relying on memory.
- Page code written without first reading the project's `next.config`, so a required flag is missing. Check each flag the code depends on; report a missing one instead of enabling it silently.
- Running `next build` only to check compilation. While editing, read compile errors from the running dev server instead.
- Refactors that undo instant navigations, such as a `cookies()` read added to a shared header. Keep `instant()` Playwright tests and rerun them.

## Example

```tsx
// app/cart/page.tsx
export default function CartPage() {
  return <Suspense fallback={<CartSkeleton />}><CartForUser /></Suspense>;
}

async function CartForUser() {
  const user = await getCurrentUser(); // reads the session cookie: inside the boundary
  return <Cart userId={user.id} />;
}

async function Cart({ userId }: { userId: string }) {
  'use cache';
  cacheLife('minutes'); // explicit, not the 15-minute default
  cacheTag(`cart-${userId}`); // the userId argument is part of the cache key
  return <CartItems items={await getCartItems(userId)} />;
}

// app/cart/actions.ts
'use server';

export async function removeItem(itemId: string) {
  const { userId } = await removeCartItem(itemId); // server-only layer checks ownership
  updateTag(`cart-${userId}`); // the response carries the updated cart
}
```

## Checklist

- Installed Next.js is patched; router, caching model, config and hosting target were read; no minimum version raised and no flag enabled unasked.
- Request APIs are awaited, read outside cached scopes and inside `<Suspense>`.
- Every cached scope calls `cacheLife`; every Server Function authenticates, authorizes the resource and validates input.
- `revalidateTag` has two arguments; `redirect` is outside `try/catch`; no removed flags or segment configs remain.
- Build, lint and tests were run, or the report lists what was only read.

## References

- Next.js blog: [16.5](https://nextjs.org/blog/next-16-5), [16.4](https://nextjs.org/blog/next-16-4), [16.3](https://nextjs.org/blog/next-16-3), [16.2](https://nextjs.org/blog/next-16-2), [16.1](https://nextjs.org/blog/next-16-1), [16](https://nextjs.org/blog/next-16), [security releases](https://nextjs.org/blog/next-security-release-program), [support policy](https://nextjs.org/support-policy)
- [Upgrading to version 16](https://nextjs.org/docs/app/guides/upgrading/version-16)
- [Migrating to Cache Components](https://nextjs.org/docs/app/guides/migrating-to-cache-components)
- [use cache](https://nextjs.org/docs/app/api-reference/directives/use-cache), [use cache: remote](https://nextjs.org/docs/app/api-reference/directives/use-cache-remote), [use cache: private](https://nextjs.org/docs/app/api-reference/directives/use-cache-private), [cacheLife](https://nextjs.org/docs/app/api-reference/functions/cacheLife), [connection](https://nextjs.org/docs/app/api-reference/functions/connection)
- [Server Actions](https://nextjs.org/docs/app/guides/server-actions), [Data Security](https://nextjs.org/docs/app/guides/data-security), [Authentication](https://nextjs.org/docs/app/guides/authentication), [Authentication with Cache Components](https://nextjs.org/docs/app/guides/authentication-with-cache-components)
- [proxy.js](https://nextjs.org/docs/app/api-reference/file-conventions/proxy), [after](https://nextjs.org/docs/app/api-reference/functions/after), [Self-Hosting](https://nextjs.org/docs/app/guides/self-hosting), [Production checklist](https://nextjs.org/docs/app/guides/production-checklist)
- [AI Coding Agents](https://nextjs.org/docs/app/guides/ai-agents), [AGENTS.md agent evals](https://vercel.com/blog/agents-md-outperforms-skills-in-our-agent-evals), [16.3 AI improvements](https://nextjs.org/blog/next-16-3-ai-improvements), [v0 case study](https://nextjs.org/blog/making-v0-navigations-instant)
- [Common App Router mistakes](https://vercel.com/blog/common-mistakes-with-the-next-js-app-router-and-how-to-fix-them), [Error handling](https://nextjs.org/docs/app/getting-started/error-handling)
