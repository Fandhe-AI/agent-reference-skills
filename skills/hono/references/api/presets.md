# Presets

Hono ships three preset entry points that differ only in the underlying router implementation. All expose the same `Hono` class API.

## Signature / Usage

```ts
import { Hono } from 'hono'         // default — SmartRouter (RegExpRouter + TrieRouter)
import { Hono } from 'hono/quick'   // SmartRouter (LinearRouter + TrieRouter)
import { Hono } from 'hono/tiny'    // PatternRouter
```

## Options / Props

| Preset | Router | Best for |
|--------|--------|----------|
| `hono` | SmartRouter (RegExpRouter + TrieRouter) | Long-running servers; best runtime performance after warm-up |
| `hono/quick` | SmartRouter (LinearRouter + TrieRouter) | Environments where the app is re-initialized per request (edge functions) |
| `hono/tiny` | PatternRouter | Resource-constrained environments; smallest bundle size |

## Notes

- `hono` (default) is recommended for most use cases: Cloudflare Workers, Bun, Deno, Node.js, Fastly Compute
- `hono/quick` prioritizes fast startup over peak throughput — suited to request-per-initialization runtimes
- `hono/tiny` trades routing capability for minimal overhead; not suitable for complex routing needs
- The API surface is identical across all three presets; switching is a one-line import change
- Since v5.0.1 / v5.0.2 `hono/tiny` (PatternRouter) throws at startup for a regex parameter that starts with `^`, contains a named group or a backreference; a parameter named `__proto__` is rejected in every preset. See [routing.md](./routing.md). Sources: https://github.com/honojs/hono/releases/tag/v5.0.1, https://github.com/honojs/hono/releases/tag/v5.0.2
- Security (GHSA-4g8q-x826-x59j): TrieRouter did not match a route ending with a slash-matching constrained parameter followed by a trailing slash, so middleware on that route did not run (the default router falls back to `TrieRouter` for such routes). Affected: `hono` >= 5.0.0, < 5.0.3 (fixed in 5.0.3) and < 4.13.27 (fixed in 4.13.27). Source: https://github.com/honojs/hono/security/advisories/GHSA-4g8q-x826-x59j
- Security (GHSA-wc4m-2pcm-27j4): LinearRouter did not try a longer match of a constrained parameter (for example `json|jsonl`), so middleware on such a route did not run in `hono/quick` or with `LinearRouter`. Affected: `hono` >= 3.2.0, < 4.13.27 (fixed in 4.13.27); v5 is not affected. Source: https://github.com/honojs/hono/security/advisories/GHSA-wc4m-2pcm-27j4

## Related

- [hono.md](./hono.md)
