---
name: programming-react
title: "React Best Practices: State, Effects, Server Components"
description: "React best practices: state boundaries, effects, memoization, Suspense and Actions, Server Components. Use when writing or reviewing React code."
license: Apache-2.0
compatibility: "Requires Node.js and a package manager."
capabilities: programming-nodejs
rules:
  - match((?i)(^|\b(please|you|lets|let's|to|and|then)\s+)(implement|refactor)\w*\b|\b(compil(e|es|ed|er|ing|ation)|build\s+(error|fail\w*|break\w*)|panic\w*|stack\s*trace|traceback|segfault|unit\s+tests?|(fix|debug)\s+(the\s+|this\s+|a\s+)?(bug|build|crash|error|test|failure)s?|write\s+(a\s+|the\s+)?(function|test|module|class|method|struct)|add\s+(a\s+|an\s+)?(function|method|endpoint|field|test)|\w+\.(tsx|jsx))\b) grep(react, package.json)
  - match((?i)(^|\b(please|you|lets|let's|to|and|then)\s+)(implement|refactor)\w*\b|\b(compil(e|es|ed|er|ing|ation)|build\s+(error|fail\w*|break\w*)|panic\w*|stack\s*trace|traceback|segfault|unit\s+tests?|(fix|debug)\s+(the\s+|this\s+|a\s+)?(bug|build|crash|error|test|failure)s?|write\s+(a\s+|the\s+)?(function|test|module|class|method|struct)|add\s+(a\s+|an\s+)?(function|method|endpoint|field|test)|\w+\.(tsx|jsx))\b) grep(@types/react, package.json)
  - content(react)
---

## Overview

Write React components where each piece of state has one owner, rendering is pure, and loading, failure and mutation states are handled. As of 2026-12: React 19.3.1 (2026-10-14) is the latest stable release, React Compiler is at 1.0 and `eslint-plugin-react-hooks` at 7.1.1. Read the installed `react` version, the framework, and the build and lint configuration first. A newer React, compiler or lint release does not authorize raising the project's minimum React version, enabling the compiler, or changing lint and build settings: write for the declared minimum and propose upgrades separately. Keep the existing routing, styling, data and state libraries unless the task is to change them.

## Mental model

A render computes UI from a snapshot of props, state and context. React may run it more than once or discard it, so it must have no side effects. Event handlers carry changes a user caused. Effects synchronize committed UI with a system outside React. State is either UI state that lives only in the browser or a cached copy of server data; the copy needs race handling and invalidation, so prefer the framework's loaders or the project's cache library when one exists.

## What each version allows

Use an API only at or above the listed version.

- 17 and 18: React Compiler runs with `target: '17'` or `'18'` plus `react-compiler-runtime`.
- 19.0 (2024-12-05): `ref` as a prop of function components (`forwardRef` still works); `<Context value>` as provider; cleanup functions returned from ref callbacks; `use`; `useActionState` (was `useFormState`), `useOptimistic`, `useFormStatus`, a function as `<form action>`. Removed: `propTypes` and `defaultProps` on function components, string refs, legacy context, `ReactDOM.render`, `ReactDOM.hydrate`, `findDOMNode`, `react-test-renderer/shallow`. `act` comes from `react`.
- 19.2 (2025-10-01): `<Activity>`, `useEffectEvent`, `cacheSignal` (Server Components only); `useId` values start with `_r_`.
- 19.3 (2026-09-09): `<ViewTransition>`, `addTransitionType`; `ref` on `<Fragment>`; `browser()` from `react-dom`; Server Components render a `<Context>` imported from a `'use client'` module; Strict Mode double-invokes effects during hydration.
- Security: the `react-server-dom-*` packages below 19.0.4, 19.1.5 or 19.2.4 allow remote code execution or denial of service. Report such a lockfile entry; the fix is a same-minor patch.
- Tooling: React Compiler 1.0 shipped 2025-10-07. `eslint-plugin-react-hooks` 6 made flat config the `recommended` preset; 7 adds the compiler-based rules to it (`set-state-in-effect`, `refs`, `purity`, `static-components` and others). They run without the compiler and replace `eslint-plugin-react-compiler`. Create React App is deprecated (2025-02-14).

## State and component boundaries

- Store minimal state and compute the rest during render: filtered lists, counts, validity.
- Replace booleans that must never be true together with one status value. Keep first load, refresh, empty result and failure distinguishable; a failed fetch is not an empty list.
- To reset a subtree's state when its identity changes, pass a different `key`, not an effect.
- Keep state next to the components that read it; lift it only to the closest shared owner. Before adding context, pass props, or pass JSX as `children`. Shareable navigation state belongs in the URL.
- A new `value` reference on a context provider re-renders every consumer, even one that reads only part of it. Put data and setters in separate contexts; keep the value stable when the compiler is off.
- Make props describe what the component does or shows, not which caller or internal branch uses it: a `variant="billing"` prop that switches branches inside the component is the caller leaking in.
- Define components at module scope; one declared inside another is a new type each render, so React destroys its state and DOM.
- Key list items by ids from the data; index keys fail when items are inserted, deleted or reordered; never generate keys during render.

## Effects

- Name the external system an effect synchronizes with before writing it. With none, compute during render or do the work in the event handler that caused it.
- List every reactive value the effect reads; never suppress `exhaustive-deps`. An object or function created during render is a new dependency each render: create it inside the effect or depend on primitive fields. A Cloudflare outage (2025-09-12) began with such an object repeating an API call.
- A fetch in an effect needs an `ignore` flag set in cleanup so a slower earlier response cannot overwrite a later one, a `res.ok` check because `fetch` does not reject on HTTP errors, and a reset of stale data and error when the input changes.
- `useEffectEvent` holds logic an effect triggers but whose inputs should not re-run it. Call it only from effects, never pass it to components or hooks, keep it out of dependency arrays, and never use it to quiet the dependency lint.
- On 19.3, `use(browser())` in a Client Component inside `<Suspense>` marks browser-only UI and replaces `typeof window` checks and mounted flags set in effects.

## Memoization and React Compiler

- Find out whether the compiler is on: `babel-plugin-react-compiler` or the framework's compiler option in the build configuration, or `react/compiler-runtime` imports in build output.
- Compiler on: write plain values and functions; add `useMemo` or `useCallback` only where identity matters for control, such as an effect dependency. Leave existing manual memoization, because removing it can change compiled output. The compiler skips components that break the Rules of React without failing the build, so fix its lint diagnostics in code you touch. `"use no memo"` is a temporary debugging opt-out.
- Compiler off: memoize only a measurably slow calculation, a prop of a `memo` component, or a value another hook depends on. One prop that is new each render defeats `memo`, and a component cannot control how callers create its props. First try moving state down or passing the expensive subtree as `children`. Code must work without memoization.

## Suspense, Actions and forms

- `use(promise)` needs the same promise object on every render: create it in a Server Component, loader, event handler or cache. `use(fetch(url))` creates a new one each render, as does `.then()` on a cached promise. `use` may be called conditionally but not inside `try`/`catch`; rejections go to the nearest error boundary.
- Suspense does not see data fetched in an effect or event handler. When visible content suspends again, the fallback replaces it unless the update ran in `startTransition` or came from `useDeferredValue`.
- An Action is a function React runs in a Transition: one passed to `startTransition`, `<form action>` or `useActionState`. A state update after `await` inside it needs another `startTransition`.
- Call the `useOptimistic` setter inside an Action; elsewhere the value flashes and reverts. The optimistic value ends with the Action, so a failure restores the real value without rollback code.
- `useActionState(reducerAction, initialState)` returns `[state, dispatchAction, isPending]`. Return expected failures as state; thrown errors reach the nearest error boundary.
- For an ordinary form, leave the inputs uncontrolled and read the values from `FormData` on submit or in an Action; control an input only when React must drive its value, such as live formatting or dependent fields.
- A function passed to `<form action>` resets uncontrolled fields when it succeeds. `useFormStatus` reports only a parent `<form>`: call it in a child of the form.
- Error boundaries do not catch errors from event handlers or asynchronous callbacks, except those thrown in a `startTransition` Action.

## Server Components and Server Functions

- Both need a supporting framework or bundler; React 19 alone does not enable them. A component is a Server Component unless its module has `'use client'` or is imported from one that does: the directive marks a boundary in the module graph, and everything behind it ships to the browser. Client Components can still be pre-rendered to HTML. `'use server'` marks Server Functions, not Server Components.
- Server Function arguments are untrusted input: validate them and check inside each function that the user may perform the action. Use Server Functions for mutations, not recommended for reading data.
- Read secrets from the environment at run time; a 2025 advisory exposed Server Function source code with hardcoded secrets.

## Activity and View Transitions

- `<Activity mode="hidden">` hides children with `display: none`, destroys their effects and keeps state and DOM; they still re-render at low priority. Use it for UI the user will likely return to; otherwise render conditionally. `<video>`, `<audio>` and `<iframe>` keep running while hidden unless an effect cleanup stops them.
- `<ViewTransition>` animates only updates from a Transition, a Suspense reveal or `useDeferredValue`. Enter and exit animate only when it sits before any DOM node. Use `name` only for shared-element transitions, unique among mounted elements. Honor `prefers-reduced-motion`.

## Defaults of generated code to undo

Reported in generated React code:

- `useState` plus `useEffect` for a value computable from props or state. Compute it during render.
- `useCallback` and `useMemo` around every function and simple calculation.
- `forwardRef` in new components, and ref callbacks without a cleanup function. With a React 19 minimum, take `ref` as a prop and return a cleanup function.
- Refs that track state. Changing a ref does not re-render; keep what rendering depends on in state, and never read or write `ref.current` during render.
- Business logic such as authentication inside components. Put it in a module outside React and connect it through a hook.

## Example

A React 19 form: validation failure as state, input kept through the automatic reset, pending state read in a child.

```jsx
import { useActionState } from "react";
import { useFormStatus } from "react-dom";

async function rename(previousState, formData) {
  const name = formData.get("name");
  if (typeof name !== "string" || name.trim() === "") {
    // Expected failure: return it, do not throw.
    return { error: "Name is required", submitted: formData };
  }
  await saveName(name); // a throw reaches the error boundary
  return { error: null, submitted: null };
}

function SaveButton() {
  // Reads the parent form; called in RenameForm, pending would stay false.
  const { pending } = useFormStatus();
  return <button disabled={pending}>Save</button>;
}

function RenameForm() {
  const [state, action] = useActionState(rename, { error: null, submitted: null });
  return (
    <form action={action}>
      <label>
        Name
        <input name="name" defaultValue={state.submitted?.get("name") ?? ""} />
      </label>
      {state.error && <p role="alert">{state.error}</p>}
      <SaveButton />
    </form>
  );
}
```

## Checklist

- React version, compiler status and lint preset come from the project; no API is newer than the minimum.
- No derivable state or contradictory flags; each effect names an external system, lists its dependencies and cleans up.
- Pending, failure and empty states are visible; stale responses are ignored; labels and keyboard interaction work.
- Server Functions validate arguments and authorize the user.
- Run the project's lint, type-check and tests when authorized; report what was run and what was only read.

## References

- [Versions](https://react.dev/versions), [changelog](https://github.com/facebook/react/blob/main/CHANGELOG.md), [releases](https://github.com/facebook/react/releases)
- Release posts: [19.3](https://react.dev/blog/2026/09/09/react-19-3), [19.2](https://react.dev/blog/2025/10/01/react-19-2), [19](https://react.dev/blog/2024/12/05/react-19), [19 upgrade guide](https://react.dev/blog/2024/04/25/react-19-upgrade-guide), [Compiler 1.0](https://react.dev/blog/2025/10/07/react-compiler-1)
- [Lint rules](https://react.dev/reference/eslint-plugin-react-hooks), [lint changelog](https://github.com/facebook/react/blob/main/packages/eslint-plugin-react-hooks/CHANGELOG.md)
- [Server Components advisories](https://react.dev/blog/2025/12/11/denial-of-service-and-source-code-exposure-in-react-server-components), [`'use server'`](https://react.dev/reference/rsc/use-server), [`'use client'`](https://react.dev/reference/rsc/use-client)
- [You Might Not Need an Effect](https://react.dev/learn/you-might-not-need-an-effect), [Synchronizing with Effects](https://react.dev/learn/synchronizing-with-effects)
- API pages: [`use`](https://react.dev/reference/react/use), [`useEffectEvent`](https://react.dev/reference/react/useEffectEvent), [`useActionState`](https://react.dev/reference/react/useActionState), [`useOptimistic`](https://react.dev/reference/react/useOptimistic), [`useTransition`](https://react.dev/reference/react/useTransition), [`Activity`](https://react.dev/reference/react/Activity), [`ViewTransition`](https://react.dev/reference/react/ViewTransition), [`browser`](https://react.dev/reference/react-dom/browser)
- [The Useless useCallback](https://tkdodo.eu/blog/the-useless-use-callback), [Why You Want React Query](https://tkdodo.eu/blog/why-you-want-react-query)
- [Before You memo()](https://overreacted.io/before-you-memo/)
- [Application State Management with React](https://kentcdodds.com/blog/application-state-management-with-react)
- [React rendering behavior](https://blog.isquaredsoftware.com/2020/05/blogged-answers-a-mostly-complete-guide-to-react-rendering-behavior/)
- [Cloudflare outage, 2025-09-12](https://blog.cloudflare.com/deep-dive-into-cloudflares-sept-12-dashboard-and-api-outage/)
- Generated code: [pavi2410](https://pavi2410.com/blog/post-react-compiler-coding-guide), [The New Stack](https://thenewstack.io/why-ai-is-generating-lowest-common-denominator-react-code/), [DEV](https://dev.to/avery_code/github-copilot-stores-derived-state-in-useeffect-this-is-why-that-breaks-your-app-4agd)
