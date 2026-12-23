# Routers

Hono ships multiple router implementations. The default `SmartRouter` automatically selects the fastest available router for the registered routes at startup.

## Router Types

| Router | Algorithm | Best For |
|--------|-----------|----------|
| `RegExpRouter` | Compiles all routes into one large RegExp for single-pass matching | General use — fastest in most scenarios |
| `TrieRouter` | Trie-tree traversal, no linear loops | Full pattern coverage where RegExpRouter is unsupported |
| `SmartRouter` | Delegates to the fastest router detected at startup | Default Hono config (wraps RegExpRouter + TrieRouter) |
| `LinearRouter` | Linear scan, no compilation step | Cold-start-sensitive environments (e.g., per-request initialization) |
| `PatternRouter` | Minimal pattern matching | Bundle-size-critical deployments (adds ~5.38 KiB gzipped) |

## Notes

- **RegExpRouter** converts route patterns into a single regular expression, outperforming tree-based algorithms in most cases. It does not support every possible routing pattern.
- **TrieRouter** handles all routing patterns and is significantly faster than Express, but slower than RegExpRouter.
- **SmartRouter** evaluates registered routes once at startup and selects the optimal router — Hono's default pairs it with `RegExpRouter` and `TrieRouter`.
- **LinearRouter** skips string compilation entirely, making it ~2.1x faster than alternatives in scenarios where the app is re-initialized per request.
- **PatternRouter** is the smallest router option; a full Hono app using only PatternRouter fits under 15 KB (5.38 KiB gzipped).
- Since v5.0.1 these route shapes throw `UnsupportedPathError` when the route is added: a literal suffix after a regex parameter (`/:id{[0-9]+}.json`) in `LinearRouter`, and a regex parameter starting with `^` (`/:id{^[0-9]+$}`) in `RegExpRouter` and `PatternRouter`. Write `/:id{[0-9]+}`; a regex parameter always matches the whole segment. Source: https://github.com/honojs/hono/releases/tag/v5.0.1
- Since v5.0.2 a regex parameter with a named group (`/:id{(?<n>[0-9]+)}`) is rejected by `RegExpRouter` and `PatternRouter`, `PatternRouter` also rejects a backreference (`/:id{(a)\1}`), and every router rejects a parameter named `__proto__`. Source: https://github.com/honojs/hono/releases/tag/v5.0.2
- With `hono` and `hono/quick` a shape rejected by one router falls back to `TrieRouter` (except `__proto__`); with `hono/tiny` or a router used directly the route now throws at startup.
- Security (GHSA-4g8q-x826-x59j): TrieRouter did not match a route ending with a slash-matching constrained parameter followed by a trailing slash, so middleware on that route did not run (the default router falls back to `TrieRouter` for such routes). Affected: `hono` >= 5.0.0, < 5.0.3 (fixed in 5.0.3) and < 4.13.27 (fixed in 4.13.27). Source: https://github.com/honojs/hono/security/advisories/GHSA-4g8q-x826-x59j
- Security (GHSA-wc4m-2pcm-27j4): LinearRouter did not try a longer match of a constrained parameter (for example `json|jsonl`), so middleware on such a route did not run in `hono/quick` or with `LinearRouter`. Affected: `hono` >= 3.2.0, < 4.13.27 (fixed in 4.13.27); v5 is not affected. Source: https://github.com/honojs/hono/security/advisories/GHSA-wc4m-2pcm-27j4

## Related

- [Benchmarks](./benchmarks.md)
- [Middleware](./middleware.md)
