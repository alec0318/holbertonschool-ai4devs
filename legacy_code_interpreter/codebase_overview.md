# Codebase Overview – jQuery 1.12.4 (legacy 1.x branch)

Open-source codebase: https://github.com/jquery/jquery, tag `1.12.4`. Measured on a local shallow clone.

## Age
- First released in 2006 (jQuery project start, from general knowledge).
- Tag `1.12.4` was committed on 2016-05-20, the last release of the 1.x line.
- The project has since moved on to 3.x, so this branch is about 10 years behind current code.

## Size
| Scope | Lines |
|-------|-------|
| `src/` (library source, JavaScript) | 9,494 total (7,775 non-blank) |
| `test/` (QUnit tests and fixtures) | 32,964 |

Measured with `wc -l` over `*.js` files; no cloc/tokei installed. The test suite is about 3.5x the size of the library.

## Dependencies
- **Runtime**: none (`"dependencies": {}`).
- **Bundled in `external/`**: Sizzle (selector engine), QUnit, Sinon, RequireJS.
- **Build and dev tooling** (pinned to 2015-era versions): Grunt 0.4.5, grunt-babel 5.0.1, grunt-contrib-jshint 0.11.2, grunt-jscs 2.1.0, grunt-contrib-uglify 0.9.2, jsdom 5.6.1, npm 2.1.12.
- **CI target** (`.travis.yml`): Node 0.10, 0.12, 4, 5, 6, all long out of support.

## Known issues and pain points
- **Browser-compat code**: about 110 lines under `src/` reference `support.*` feature checks, and about 150 mention "IE". Much of it exists for IE6–8, which nobody targets today.
- **Outdated toolchain**: Grunt 0.4 and `npm@2` pin old Node versions, so `npm install` is unlikely to work on a current Node without changes (not tried).
- **Deprecated APIs**: about 66 uses of helpers such as `jQuery.isArray`, `isFunction`, `type`, `trim` and `parseJSON`, which have native equivalents (`Array.isArray`, `String.prototype.trim`, `JSON.parse`) and were later deprecated.
- **Monolithic design**: the `jQuery` object plus plugin methods share state, which makes modules tightly coupled. The build concatenates files with an AMD wrapper rather than using ES modules.
- **Security**: 1.x lines have known XSS fixes (for example in `.html()` and `$(selector)` handling) that only landed in later versions.

## Why it suits legacy-code analysis
It is large enough to be non-trivial, has no runtime dependencies to untangle, has strong tests to anchor refactors, and has well-documented history to compare against.
