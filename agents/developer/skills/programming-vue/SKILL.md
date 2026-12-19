---
name: programming-vue
title: "Vue Best Practices: Reactivity, Components, SSR"
description: "Vue 3 best practices: reactivity rules, script setup components, state and routing, SSR hydration, testing. Use when writing or reviewing Vue.js code."
license: Apache-2.0
compatibility: "Requires Node.js and a package manager."
capabilities: programming-nodejs
rules:
  - match((?i)(^|\b(please|you|lets|let's|to|and|then)\s+)(implement|refactor)\w*\b|\b(compil(e|es|ed|er|ing|ation)|build\s+(error|fail\w*|break\w*)|panic\w*|stack\s*trace|traceback|segfault|unit\s+tests?|(fix|debug)\s+(the\s+|this\s+|a\s+)?(bug|build|crash|error|test|failure)s?|write\s+(a\s+|the\s+)?(function|test|module|class|method|struct)|add\s+(a\s+|an\s+)?(function|method|endpoint|field|test)|\w+\.(vue))\b) file(*.vue)
  - match((?i)(^|\b(please|you|lets|let's|to|and|then)\s+)(implement|refactor)\w*\b|\b(compil(e|es|ed|er|ing|ation)|build\s+(error|fail\w*|break\w*)|panic\w*|stack\s*trace|traceback|segfault|unit\s+tests?|(fix|debug)\s+(the\s+|this\s+|a\s+)?(bug|build|crash|error|test|failure)s?|write\s+(a\s+|the\s+)?(function|test|module|class|method|struct)|add\s+(a\s+|an\s+)?(function|method|endpoint|field|test)|\w+\.(vue))\b) file(src/**/*.vue)
  - match((?i)(^|\b(please|you|lets|let's|to|and|then)\s+)(implement|refactor)\w*\b|\b(compil(e|es|ed|er|ing|ation)|build\s+(error|fail\w*|break\w*)|panic\w*|stack\s*trace|traceback|segfault|unit\s+tests?|(fix|debug)\s+(the\s+|this\s+|a\s+)?(bug|build|crash|error|test|failure)s?|write\s+(a\s+|the\s+)?(function|test|module|class|method|struct)|add\s+(a\s+|an\s+)?(function|method|endpoint|field|test)|\w+\.(vue))\b) file(vite.config.ts)
  - match((?i)(^|\b(please|you|lets|let's|to|and|then)\s+)(implement|refactor)\w*\b|\b(compil(e|es|ed|er|ing|ation)|build\s+(error|fail\w*|break\w*)|panic\w*|stack\s*trace|traceback|segfault|unit\s+tests?|(fix|debug)\s+(the\s+|this\s+|a\s+)?(bug|build|crash|error|test|failure)s?|write\s+(a\s+|the\s+)?(function|test|module|class|method|struct)|add\s+(a\s+|an\s+)?(function|method|endpoint|field|test)|\w+\.(vue))\b) file(nuxt.config.ts)
  - content(vue)
  - content(vue.js)
  - content(nuxt)
  - content(pinia)
  - match((?i)\b(vuex|vue\s*router|composition\s+api|options\s+api|script\s+setup|defineProps|defineEmits|defineModel|v-model|vapor\s+mode)\b)
---

## Overview

Write Vue 3 single-file components with reactive connections that hold, typed props and events, and matching server and client renders. As of 2026-12: Vue 3.5.47 (2026-12-03) is the stable release; Vue 3.6 is at release candidate 18 (2026-12-04) and is not stable. Vue 2 reached end of life on 2023-12-31. Also current: Vue Router 5.6.1, Pinia 4.1.0, Vite 8.4.1, Vitest 5.1.2, Nuxt 4.7.1.

Before editing, read the installed versions of `vue`, router, store, Vite or Nuxt, and the API style in use (Composition or Options API, `<script setup>`, TypeScript). Keep what the project uses. A newer release or a newer toolchain on the machine does not authorize raising the project's minimum versions or changing its settings.

## Mental model

A component's `setup` runs once. Vue records a dependency when a reactive property is read during the synchronous run of a render, a `computed` getter or a watcher. A value read outside those, copied out of a reactive object, or read after an `await` is a snapshot with no connection.

## Version gates

Use a feature only at or above its line.

- Vue 3.3: `generic` attribute on `<script setup>`, `defineOptions`, `defineSlots`, imported types in `defineProps`, `defineEmits<{ change: [id: number] }>()`, `toValue()` and `MaybeRefOrGetter`.
- Vue 3.4: `defineModel()` is stable and is the recommended way to implement component `v-model`; `:id` same-name shorthand; watcher option `once: true`; a `computed` getter receives its previous value and triggers effects only when the value changed.
- Vue 3.5: variables destructured from `defineProps` stay reactive, and native defaults (`const { count = 0 } = defineProps<{ count?: number }>()`) replace `withDefaults`; `useTemplateRef('name')` replaces a `ref(null)` named after the template `ref`; `useId()`; `onWatcherCleanup()`; numeric `deep` on watchers; `data-allow-mismatch`; lazy hydration of async components (`hydrate: hydrateOnVisible()`); `<Teleport defer>`.
- Vue 3.6 (release candidate): Vapor Mode, and `@vue/reactivity` rebuilt on alien-signals. Vue's release policy: no pre-releases in production, and pin them to an exact version.
- Vue Router 5 (2026-01-29): no breaking changes for Vue Router 4 code that does not use unplugin-vue-router (file-based routing moved into core). Since 5.0.3, calling `next` in a navigation guard logs a deprecation warning: return `false`, a route location, or nothing.
- Pinia 4 (2026-07-14): ESM only, and `@vue/devtools-api` must be installed next to `pinia`.
- Vite 8 (2026-03-12): Rolldown and Oxc replace Rollup and esbuild; it needs Node.js 20.19+ or 22.12+. `build.rollupOptions` is renamed `build.rolldownOptions` and the `esbuild` option is deprecated for `oxc`; the old names are still converted.
- Vitest 5 (2026-09-03): requires Node.js 22 and Vite 6.4, clears mocks before each test by default, and fails a test whose asynchronous assertion is not awaited.

## Reactivity rules

- Declare state with `ref`. `reactive` cannot hold primitives, cannot be replaced, and loses its connection when a property is destructured or passed to a function. Composables return a plain object of refs.
- Hold large data that is replaced as a whole (fetched lists) and external library instances in `shallowRef`. Update it by assigning `.value`; mutating inside it triggers nothing.
- Pass a prop to `watch` or a composable as a getter (`() => props.id`, or `() => id` when destructured), never as the bare value. A composable taking `MaybeRefOrGetter` reads it with `toValue()` inside its watcher, so the read is tracked.
- `watchEffect` tracks only what it reads before its first `await`. For asynchronous work use `watch` with an explicit source.
- `watch(reactiveObject, ...)` is implicitly deep and traverses every nested property; a getter returning an object fires only when the object is replaced. Watch the property you need, or cap traversal with a numeric `deep`.
- Create watchers and register lifecycle hooks synchronously in `setup`. A watcher created in a timer or promise callback is not bound to the component and leaks.
- Cancel stale asynchronous work in the watcher. Call `onWatcherCleanup()` before the first `await`; after one, or below Vue 3.5, use the callback's `onCleanup` argument.
- Keep `computed` getters free of side effects and never mutate their result. A getter that builds a new object each run always counts as changed: compare with the previous value and return it when nothing differs.
- `defineModel({ default })` de-syncs when the parent passes no value: the parent holds `undefined`, the child the default. Set the initial value in the parent.

## Components and templates

- Keep props passed to list children stable: pass `:active="item.id === activeId"`, not `:active-id="activeId"`, so that only the items whose state changed update.
- Never mutate a prop, including nested fields of object props; emit an event.
- Name every component with two or more words (`BaseTooltip`, not `Tooltip`), except the root `App`; the essential preset of eslint-plugin-vue rejects single-word names.
- With `provide` and `inject`, keep mutations inside the provider, wrap the value in `readonly()` to enforce that, and use `Symbol` keys in a large app or a library.
- A `<script setup>` component exposes nothing to a parent's template ref; list what the parent may call in `defineExpose`.
- Top-level `await` in `<script setup>` compiles to `async setup()`, which needs a `<Suspense>` ancestor, still an experimental feature. Do not add it to a project without Suspense.
- Give `v-for` a stable id as `:key`, and never put `v-if` on the same element.
- Never pass user-provided content to `v-html` or use it as a component template. Sanitize user-provided URLs on the backend.
- Type-check with `vue-tsc`, not `tsc`. Pin `vue` with a tilde range (`~3.5.47`): a minor release may change TypeScript definitions incompatibly.

## State and routing

- A Pinia setup store returns every state ref, and none of them `readonly`; otherwise SSR, devtools and plugins break. Put private state in a second store used only inside the first.
- Read the store object directly (`store.count`). Destructure state only through `storeToRefs()`; actions can be destructured directly.
- Hold replaceable arrays and objects of a store in `ref`, not `reactive`: assigning `store.items = []` to a `reactive` field disconnects it from the store state without an error. Type empty state as `ref<User>()`, not `ref({} as User)`.
- Do not write getters that only return state. Keep state that must survive a reload or a shared link (filters, pagination) in the route query, not the store.
- Call `useStore()` inside `setup`, a navigation guard, or a function that runs after Pinia is installed, not at module top level.
- Load every route with a dynamic import (`() => import('./UserView.vue')`). Do not use `defineAsyncComponent` for a route component.
- A param change reuses the component instance, so `onMounted` does not run again. Watch `() => route.params.id`, not the whole `route`, or set `props: true` on the route and take the param as a prop.

## SSR and hydration

- Module-level state (a `ref`, `reactive` object or store singleton) is shared by every request on the server and leaks one user's data into another response. Create the app, router and stores per request. In Nuxt, use `useState('key', init)`, not an exported `ref`.
- Only `setup` and the Options API `beforeCreate` and `created` run on the server. Browser globals, timers and listeners go in `onMounted`, with cleanup on unmount.
- Hydration mismatches come from invalid HTML nesting (`<div>` inside `<p>`), random values, and time-zone dependent output. Fix the cause: generate ids with `useId()` and render client-only values after mount. Use `data-allow-mismatch` only for values that must differ, limited to `text`, `children`, `class`, `style` or `attribute`.
- Under SSR, teleport into a dedicated container, not `<body>`.
- In Nuxt, fetch in `setup` with `useFetch` or `useAsyncData`; a bare `$fetch` there runs on the server and again on the client. Use `$fetch` for requests made only from the browser.

## Vapor Mode (3.6 release candidate)

- Vapor Mode compiles a component without the virtual DOM; opt in with `<script setup vapor>`. The release notes recommend it for a performance-sensitive page or a small new app, with Vapor and virtual-DOM regions kept apart.
- Vapor components do not support the Options API, `app.config.globalProperties`, `getCurrentInstance()` (returns `null`), `@vue:` lifecycle events or `v-memo`, and their template refs do not expose `$el`, `$props` or `$attrs`.

## Testing

- Assert what a component does through its props, emitted events, slots and rendered DOM. Do not assert private state or methods, and do not rely on snapshots alone.
- `await` the Vue Test Utils methods `trigger()` and `setValue()`. For promises Vue does not know about, `await flushPromises()`.
- `createTestingPinia()` stubs every action by default; pass `stubActions: false` to run them.

## Defaults of generated code to undo

Reviewers of machine-written Vue code report these defaults.

- Options API (`data()`, `methods`) in a Composition API project. Match the neighbouring files.
- `reactive` where separate refs are safer. Use `ref`.
- A whole feature in one component. Split it by responsibility and move stateful logic into composables.

Separately, when the installed version has the replacement, do not write the older form: a `modelValue` prop with an `update:modelValue` emit, `withDefaults`, `next()` in guards, `build.rollupOptions`, or Vuex (in maintenance mode; new code uses Pinia).

## Example

A composable that takes a getter, holds fetched data shallowly and drops a stale response (Vue 3.5+).

```vue
<script setup lang="ts">
import { onWatcherCleanup, shallowRef, toValue, watch, type MaybeRefOrGetter } from 'vue'

type User = { id: string; name: string }

function useUser(id: MaybeRefOrGetter<string>) {
  const user = shallowRef<User>() // replaced as a whole, so no deep proxy
  watch(
    () => toValue(id),
    async (currentId) => {
      let stale = false
      onWatcherCleanup(() => { stale = true }) // before the first await
      const response = await fetch(`/api/users/${currentId}`)
      const data: User = await response.json()
      if (!stale) user.value = data // a newer id has its own request
    },
    { immediate: true },
  )
  return { user }
}

const { id } = defineProps<{ id: string }>()
const { user } = useUser(() => id) // a getter keeps the destructured prop reactive
</script>

<template>
  <p v-if="user">{{ user.name }}</p>
</template>
```

## Checklist

- Installed versions and API style were read first; nothing written needs a newer version; no pre-release in production.
- No destructured `reactive` object, no bare prop passed to `watch` or a composable, no side effect in `computed`.
- No prop is mutated; SSR state is created per request.
- Lint, `vue-tsc` and component tests were run, or the report says they were not.

## References

- [Vue release policy](https://vuejs.org/about/releases), [core releases](https://github.com/vuejs/core/releases), [3.6 RC notes](https://github.com/vuejs/core/releases/tag/v3.6.0-rc.1)
- Announcements: [3.5](https://blog.vuejs.org/posts/vue-3-5), [3.4](https://blog.vuejs.org/posts/vue-3-4), [3.3](https://blog.vuejs.org/posts/vue-3-3)
- Vue guide: [reactivity](https://vuejs.org/guide/essentials/reactivity-fundamentals.html), [watchers](https://vuejs.org/guide/essentials/watchers.html), [props](https://vuejs.org/guide/components/props.html), [composables](https://vuejs.org/guide/reusability/composables.html), [performance](https://vuejs.org/guide/best-practices/performance.html), [security](https://vuejs.org/guide/best-practices/security.html), [SSR](https://vuejs.org/guide/scaling-up/ssr.html), [testing](https://vuejs.org/guide/scaling-up/testing.html)
- Pinia: [stores](https://pinia.vuejs.org/core-concepts/), [testing](https://pinia.vuejs.org/cookbook/testing.html), author's [mistakes](https://masteringpinia.nuxt.dev/blog/top-5-mistakes-to-avoid-when-using-pinia) and [tips](https://masteringpinia.nuxt.dev/blog/my-top-5-tips-for-using-pinia)
- Vue Router: [guards](https://router.vuejs.org/guide/advanced/navigation-guards.html), [lazy loading](https://router.vuejs.org/guide/advanced/lazy-loading.html), [version 5](https://router.vuejs.org/guide/migration/v4-to-v5.html)
- [Vite 8 migration](https://vite.dev/guide/migration), [Vitest 5](https://github.com/vitest-dev/vitest/releases/tag/v5.0.0), [Nuxt data fetching](https://nuxt.com/docs/4.x/getting-started/data-fetching)
- Style: [Vue essential rules](https://vuejs.org/style-guide/rules-essential.html)
- Generated code: [Vue in the Age of AI](https://www.programwitherik.com/blog/vue-in-the-age-of-ai/), [Vue agent skills](https://vueschool.io/articles/vuejs-tutorials/vue-agent-skills-for-reliable-ai-development/), [vuejs-ai skills](https://github.com/vuejs-ai/skills)

