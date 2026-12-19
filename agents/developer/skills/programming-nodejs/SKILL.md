---
name: programming-nodejs
title: "Node.js Best Practices: Event Loop, ESM, Shutdown"
description: "Node.js best practices for JavaScript backends: ES modules, event-loop safety, HTTP servers, graceful shutdown, node:test. Use when writing Node.js code."
license: Apache-2.0
compatibility: "Requires Node.js and a package manager."
capabilities: programming-nodejs
rules:
  - match((?i)(^|\b(please|you|lets|let's|to|and|then)\s+)(implement|refactor)\w*\b|\b(compil(e|es|ed|er|ing|ation)|build\s+(error|fail\w*|break\w*)|panic\w*|stack\s*trace|traceback|segfault|unit\s+tests?|(fix|debug)\s+(the\s+|this\s+|a\s+)?(bug|build|crash|error|test|failure)s?|write\s+(a\s+|the\s+)?(function|test|module|class|method|struct)|add\s+(a\s+|an\s+)?(function|method|endpoint|field|test)|\w+\.(js|mjs|cjs))\b) file(.nvmrc)
  - match((?i)(^|\b(please|you|lets|let's|to|and|then)\s+)(implement|refactor)\w*\b|\b(compil(e|es|ed|er|ing|ation)|build\s+(error|fail\w*|break\w*)|panic\w*|stack\s*trace|traceback|segfault|unit\s+tests?|(fix|debug)\s+(the\s+|this\s+|a\s+)?(bug|build|crash|error|test|failure)s?|write\s+(a\s+|the\s+)?(function|test|module|class|method|struct)|add\s+(a\s+|an\s+)?(function|method|endpoint|field|test)|\w+\.(js|mjs|cjs))\b) file(.node-version)
  - match((?i)(^|\b(please|you|lets|let's|to|and|then)\s+)(implement|refactor)\w*\b|\b(compil(e|es|ed|er|ing|ation)|build\s+(error|fail\w*|break\w*)|panic\w*|stack\s*trace|traceback|segfault|unit\s+tests?|(fix|debug)\s+(the\s+|this\s+|a\s+)?(bug|build|crash|error|test|failure)s?|write\s+(a\s+|the\s+)?(function|test|module|class|method|struct)|add\s+(a\s+|an\s+)?(function|method|endpoint|field|test)|\w+\.(js|mjs|cjs))\b) grep(fastify|express|@nestjs|hono|koa, package.json)
  - content(node.js)
  - content(nodejs)
  - content(fastify)
  - content(nestjs)
  - match((?i)\b(sigterm|graceful\s+shutdown|event[\s-]?loop|node:test|worker[\s_]threads)\b)
  - match((?i)\bexpress(\.js|js)\b|\bexpress\s+(app|server|routes?|router|middleware)\b)
---

## Overview

Write Node.js services and JavaScript that stay responsive under load, fail visibly and shut down cleanly: runtime, language features, modules, packages, async code and servers. As of 2026-12 the current release is Node.js 26.14.0 (LTS, 2026-11-30) with npm 11.21.3.

Before changing anything, read the project's floor (`engines.node`, `.nvmrc` or `.node-version`, the CI matrix), `"type"` in the nearest `package.json`, the framework, the test runner and the package manager. Write for that floor. A newer Node.js or npm on the machine does not allow raising `engines`, changing `"type"`, switching the package manager or using an API the floor lacks. Propose such a change instead of making it.

## Mental model

One JavaScript thread runs every request. Anything that occupies it (CPU work, synchronous file or crypto calls, parsing a large JSON body, a long run of promises that never waits on I/O) stalls every connection. Anything without an end (a call with no deadline, an unread response body) leaks until the process dies. Node.js trusts the code it runs: dependencies get the same disk and network access as your own code.

## Release lines (as of 2026-12)

| Line | Status | End of life |
|---|---|---|
| 26 | LTS since 2026-10-28, maintenance from 2027-10-20 | 2029-04-30 |
| 24 | LTS, maintenance since 2026-10-20 | 2028-04-30 |
| 22 | LTS, maintenance | 2027-04-30 |
| 20, 25 | end of life | passed |
| 27 | alpha; first release 2027-04-22 | 2030-04-30 |

Use an LTS line in production; read nodejs.org/en/about/previous-releases before recommending one. From Node.js 27 there is one major a year and each becomes LTS; before that, odd-numbered lines never did.

## What each version allows

Each line names the first release with a feature; use only lines at or below the project's floor. The history table on each API page lists backports.

- 20.19, 22.12: `require()` of an ES module without a flag (stable in 25.4); import attributes and JSON modules stable
- 22.0: `node --watch` stable; `Array.fromAsync`, `Set` methods, iterator helpers
- 22.13: permission model stable; `node:sqlite` needs no flag
- 22.16, 24.0: `import.meta.dirname` and `import.meta.filename` stable (`fs.glob()` from 22.17)
- 22.18: type stripping on by default (stable in 24.12, 25.2)
- 22.21, 24.10: `--env-file` stable
- 24.0: `using` declarations, `RegExp.escape`, `Error.isError`; `url.parse()` warns at runtime
- 26.0: `Temporal`, `Map.prototype.getOrInsert()`, `Iterator.concat()`; `module.register()` warns (use `module.registerHooks()`); `writeHeader()`, `_stream_*` modules and `--experimental-transform-types` removed
- 26.1: `message.signal` on incoming HTTP requests; `crypto.randomUUIDv7()`
- 26.11: `node:sqlite` `Database` class; `DatabaseSync` is a deprecated alias
- 26.14: test runner watch mode stable

Still experimental in 26.14: test coverage (`--experimental-test-coverage`), `mock.module()`, `import.meta.main`, `--allow-net`; `node:sqlite` is a release candidate. Check the installed version before gating CI.

## Modules and packages

- Take the module system from the file: `.mjs` and `.cjs` are fixed, `.js` follows `"type"` in the nearest `package.json`. In ES modules relative imports need the file extension, and `import.meta.dirname` replaces `__dirname`.
- Import built-ins with the `node:` prefix. A package cannot shadow a prefixed name, and `node:test` and `node:sqlite` exist only with it.
- Publish a new library as ES modules through an `"exports"` field. CommonJS callers can `require()` it on 20.19, 22.12 and later unless its module graph has top-level `await` (`ERR_REQUIRE_ASYNC_MODULE`). Add a CommonJS build only for an older floor.
- Prefer a built-in to a new dependency: `fetch`, `node:test`, `node --watch`, `--env-file`, `util.parseArgs()`, `fs.glob()`.
- Lint against the floor: in `eslint-plugin-n`, `n/no-unsupported-features/node-builtins` reads `engines.node`, and `n/no-deprecated-api` reports deprecated APIs.

## TypeScript without a build step

Type stripping deletes annotations and checks nothing; keep `tsc --noEmit` in CI.

- Only erasable syntax runs. `enum`, `namespace` with runtime code, parameter properties and import aliases throw `ERR_UNSUPPORTED_TYPESCRIPT_SYNTAX`; decorators are a parser error; `.tsx` is unsupported.
- Import types with `import type` or an inline `type` modifier and write real extensions (`./file.ts`).
- Node.js ignores `tsconfig.json`, so `paths` aliases fail; use `"imports"` entries that start with `#`. In `tsconfig.json` set `erasableSyntaxOnly`, `verbatimModuleSyntax`, `noEmit`, `target: "esnext"`, `module: "nodenext"` and `rewriteRelativeImportExtensions` so `tsc` rejects what Node.js cannot run.
- Node.js refuses `.ts` files under `node_modules`; publish JavaScript.

## Event loop and async

- An `await` on an already-resolved value does not return to the event loop, so a long loop of such awaits blocks I/O like synchronous code. Yield between chunks with `setImmediate` from `node:timers/promises`, or move the work to a `node:worker_threads` pool, never a process per request.
- Judge load by event loop utilization (`performance.eventLoopUtilization()`) and delay (`perf_hooks.monitorEventLoopDelay()`), not CPU or memory alone: at 100% CPU a process can still respond, and Node.js uses the memory it is given.
- In `async` functions `return await` adds no microtask and keeps the stack frame; prefer it.
- An `async` listener on an `EventEmitter` turns a throw into an unhandled rejection. Catch inside it or create the emitter with `captureRejections: true`; never make the `'error'` listener `async`.
- An emitter, stream or socket that emits `'error'` with no listener exits the process. Connect streams with `pipeline` from `node:stream/promises`: it destroys every stage on error, while `.pipe()` leaves the destination open.
- An unhandled rejection becomes an uncaught exception by default. Log and exit; do not resume from `'uncaughtException'`, the process state is undefined. Let the supervisor restart it.
- In a CLI set `process.exitCode` and return; `process.exit()` can truncate pending stdout output.

## HTTP clients

- Give every outbound call, `fetch` and database queries alike, a deadline and the caller's cancellation: `AbortSignal.any([signal, AbortSignal.timeout(ms)])`. Where the driver takes no signal, set its own timeout (for example `statement_timeout`).
- Read or cancel every `fetch` response body, on error statuses too. Garbage collection frees the connection too late, causing connection exhaustion and stalls.
- `res.json()` and `res.text()` buffer the whole body. For a source you do not control, read `res.body` as a stream and enforce a size limit.

## HTTP servers

- Defaults are loose: `requestTimeout` 300 s, `keepAliveTimeout` 5 s, `timeout` and `maxRequestsPerSocket` 0 (no limit). Set them and `headersTimeout` on purpose and put a reverse proxy in front, so slow clients cannot hold connections.
- Never set `insecureHTTPParser` or run `--inspect` in production. Compare secrets with `crypto.timingSafeEqual`; hash passwords with `crypto.argon2()` (`argon2id`, 24.7+) or `crypto.scrypt`.
- Validate untrusted JSON against a schema. In recursive merges reject `__proto__`, `constructor` and `prototype` keys; test keys with `Object.hasOwn()`.
- Start child processes with `execFile` or `spawn` and an argument array. `exec` and `shell: true` hand shell metacharacters in input to a shell; `args` with `shell: true` is deprecated (DEP0190).

## Shutdown and containers

- On `SIGTERM`: fail readiness, call `server.close()` (stops accepting, closes idle keep-alive connections), wait for in-flight requests up to a fixed deadline, then `server.closeAllConnections()`, close pools and queues, exit. No deadline means a hung deploy.
- In a container start with `CMD ["node", "server.js"]`, not `npm start`, so signals reach Node.js instead of npm. Node.js is not designed to run as PID 1: add an init (`docker run --init` or `tini`) and run as the non-root `node` user.

## Dependencies and supply chain

- Commit the lockfile; CI runs `npm ci`, which fails on a lockfile mismatch, then `npm audit` so known-vulnerable dependencies fail the build.
- Install scripts depend on the npm major; check `npm --version`. npm 12 (2026-07-08) blocks dependency lifecycle scripts unless the root `package.json` lists the package in `allowScripts`; approve one package at a time with `npm approve-scripts <pkg>` after reading its script. It also refuses git and remote-tarball dependencies by default (`allow-git`, `allow-remote`). Node.js 24 and 26 bundle npm 11, which still runs those scripts: set `ignore-scripts=true` there.
- Set `min-release-age` (npm 11.10.0+, in days) as a cooldown on new releases; pass `--min-release-age=0` when a security fix cannot wait.
- Before publishing, `npm publish --dry-run` shows which files ship.

## Permission model

`--permission` denies file system, network, child process, worker, native addon, WASI and inspector access unless an `--allow-*` flag grants it. `--permission-audit` finds the grants an app needs: it reports each would-be denial on a `node:permission-model:*` diagnostics channel and blocks nothing. It guards against accidents and is not a sandbox: malicious code can bypass it, symbolic links are followed outside granted paths, a worker with its own `execArgv` loses the grants, and `--env-file` is read before it starts. Isolate untrusted code at the OS level.

## Testing and diagnostics

- For new code `node:test` is stable (`node --test`). Each test file runs in its own child process by default, so files share no in-memory state.
- In tests listen on port 0 and read `server.address().port`, so parallel files do not collide.
- CPU: `node --cpu-prof app.js`, then open the `.cpuprofile` in Chrome DevTools. Memory leak: heap snapshot, repeat the action, second snapshot, compare for large positive deltas. A snapshot stops the main thread and can double heap use; take one only where the process may crash.

## Defaults of generated code to undo

Reported in machine-written code:

- Invented package names. Confirm a package exists and is the one you mean (`npm view <name>`); attackers register names that models invent.
- `require` or `__dirname` in an ES module, `import` in a CommonJS file. Check the file's module system first.
- Deprecated APIs: `url.parse()` (use `new URL()`), `module.register()`, `DatabaseSync` (use `Database` only when the floor is 26.11 or later). Run tests with `--throw-deprecation` so a deprecated call fails.
- API migrations that pass typical inputs yet return wrong results. Test the edge case the release note or deprecation entry describes.
- Rethrowing with a more specific message and dropping the original error. Pass it as `new Error(message, { cause: err })` instead of copying its message.
- Weak randomness, code injection, cross-site scripting. Create tokens with `crypto.randomUUID()` or `crypto.randomBytes()`, not `Math.random()`; keep input out of `eval` and `new Function`; escape output for its context.

## Example

An upstream call with a bounded wait, caller cancellation and a released connection:

```js
async function getUser(id, { signal }) {
  const res = await fetch(new URL(encodeURIComponent(id), USERS_URL), {
    // No deadline or cancellation applies unless a signal is passed.
    signal: AbortSignal.any([signal, AbortSignal.timeout(5_000)]),
  });
  if (!res.ok) {
    await res.body?.cancel(); // an unread body keeps the connection busy
    throw new Error(`users responded ${res.status}`);
  }
  return await res.json(); // await keeps getUser in the stack trace
}
```

## Checklist

- Code runs on the project's floor; `engines`, `"type"` and the package manager are unchanged.
- Imports match the file's module system; built-ins use `node:`.
- Outbound calls have a deadline; response bodies are read or cancelled.
- No CPU-bound loop or synchronous I/O on a request path; `'error'` events are handled.
- Server timeouts set; shutdown has a deadline; the container starts `node`.
- Lockfile committed; install scripts reviewed; new packages confirmed to exist.
- Tests were run, or the report says they were not.

## References

- [Node.js releases](https://nodejs.org/en/about/previous-releases), [schedule](https://github.com/nodejs/Release/blob/main/schedule.json), [version index](https://nodejs.org/dist/index.json), [26 changelog](https://github.com/nodejs/node/blob/main/doc/changelogs/CHANGELOG_V26.md), [24.0.0](https://nodejs.org/en/blog/release/v24.0.0), [22 announcement](https://nodejs.org/en/blog/announcements/v22-release-announce)
- Node.js API: [TypeScript](https://nodejs.org/api/typescript.html), [permissions](https://nodejs.org/api/permissions.html), [test](https://nodejs.org/api/test.html), [modules](https://nodejs.org/api/modules.html), [esm](https://nodejs.org/api/esm.html), [packages](https://nodejs.org/api/packages.html), [http](https://nodejs.org/api/http.html), [events](https://nodejs.org/api/events.html), [stream](https://nodejs.org/api/stream.html), [process](https://nodejs.org/api/process.html), [cli](https://nodejs.org/api/cli.html), [deprecations](https://nodejs.org/api/deprecations.html)
- [Security practices](https://nodejs.org/en/learn/getting-started/security-best-practices), [heap snapshots](https://nodejs.org/en/learn/diagnostics/memory/using-heap-snapshot), [Docker and Node.js](https://github.com/nodejs/docker-node/blob/main/docs/BestPractices.md), [undici](https://github.com/nodejs/undici/blob/main/README.md)
- [Nine Node Pillars](https://www.platformatichq.com/node-principles), [Broken Promises](https://www.nearform.com/blog/optimise-node-js-performance-avoiding-broken-promises/), [require(esm)](https://joyeecheung.github.io/blog/2025/12/30/require-esm-in-node-js-from-experiment-to-stability/)
- [npm changelog](https://github.com/npm/cli/blob/latest/CHANGELOG.md), [config](https://docs.npmjs.com/cli/v11/using-npm/config), [approve-scripts](https://docs.npmjs.com/cli/v12/commands/npm-approve-scripts)
- [eslint-plugin-n](https://github.com/eslint-community/eslint-plugin-n/tree/master/docs/rules), [no-return-await](https://eslint.org/docs/latest/rules/no-return-await), [require-atomic-updates](https://eslint.org/docs/latest/rules/require-atomic-updates), [TC39 finished proposals](https://github.com/tc39/proposals/blob/main/finished-proposals.md)
- [Error cause](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error/cause)
- Generated code: [package hallucinations](https://arxiv.org/abs/2406.10279), [Copilot weaknesses](https://arxiv.org/abs/2310.02059), [migration repairs](https://arxiv.org/abs/2611.08269), [deprecated APIs](https://arxiv.org/abs/2406.09834), [Veracode](https://www.veracode.com/blog/genai-code-security-report/), [module mix-ups](https://dev.to/attilaalbert/ai-coding-tools-and-require-is-not-defined-in-es-module-scope-fix-nodes-esm-vs-commonjs-mix-ups-2k2c)
