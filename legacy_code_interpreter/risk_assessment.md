# Risk Assessment – jQuery 1.12.4

Risks of keeping or modifying this legacy codebase, based on [codebase_overview.md](codebase_overview.md) and [ai_explanations.md](ai_explanations.md).

| Risk | Severity | Notes |
|------|----------|-------|
| Known security flaws (XSS in HTML handling, prototype pollution in deep `extend`) | High | `jQuery.extend` has no `__proto__` guard (`src/core.js:123`). Later 1.x/3.x releases fixed XSS and pollution bugs that were never backported to 1.12.4. |
| Unsupported, end-of-life release | High | Last 1.x release was 2016-05-20. No security patches are expected, and anything using it inherits every later-discovered flaw. |
| Outdated build and test toolchain | High | Grunt 0.4.5, npm 2, jsdom 5.6 and a CI matrix of Node 0.10–6. Building or testing on a current Node will probably fail without rework (not tried). |
| Deprecated and removed APIs | Medium | About 66 uses of helpers like `isArray`, `isFunction`, `trim` and `parseJSON`. Some were later deprecated, so upgrading breaks any code that still relies on them. |
| Non-standard promise behaviour (`Deferred`) | Medium | `then` does not convert thrown exceptions into rejections and runs callbacks synchronously (`src/deferred.js:26`). Migrating to native `Promise` can change behaviour. |
| Tight coupling between modules | Medium | A shared `jQuery` object with plugin methods attached makes it hard to change one module in isolation. |
| Dead browser-compat code | Medium | About 110 `support.*` checks and about 150 "IE" mentions for IE6–8. It adds complexity and risk every time the code is touched. |
| Fragile shared state in `Callbacks` | Low | A throwing callback can leave `firing` stuck at `true` (`src/callbacks.js:67`). Rare in practice, but hard to debug. |
| Slow delegated event dispatch | Low | Selector matching reruns per ancestor on every event (`src/event.js:508`). Only noticeable with many handlers on deep DOM trees. |

## Suggested priority

1. Upgrade to a supported jQuery version, or drop jQuery for native APIs (fixes the High items).
2. Before changing any code, run the existing QUnit suite as a safety net.
3. Fix the Medium items during the upgrade; leave the Low items unless profiling shows a problem.

*Severity is my judgment from reading the code, not from a security scanner. Nothing here was exploited or benchmarked.*
