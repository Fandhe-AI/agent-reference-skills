# Deno

Run Hono on Deno or deploy to Deno Deploy. Uses `Deno.serve()` as the entry point.

## Signature / Usage

```ts
import { Hono } from 'hono'

const app = new Hono()
app.get('/', (c) => c.text('Hello Deno!'))

Deno.serve(app.fetch)
// or with port:
Deno.serve({ port: 8787 }, app.fetch)
```

## Notes

- Initialize with `deno init --npm hono --template=deno my-app`
- Static files: import `serveStatic` from the `@hono/deno` package (install with `deno add jsr:@hono/deno`); options include `root`, `rewriteRequestPath`, `mimes`, `onFound`, `onNotFound`, `precompressed`, `allowPercentInPath`
- Since v4.13.11 `serveStatic` rejects request paths that still contain `%` after decoding; `allowPercentInPath: true` allows file names with a literal `%`
- `hono/deno` was deprecated in v4.13.10 and is removed in v5
- When importing middleware, use the same registry (npm or JSR) throughout to ensure correct TypeScript types
- Deno Deploy: the official link is now https://docs.deno.com/deploy/ (was `/deploy/manual/`).
- Testing: use `Deno.test` with `@std/assert`
- Default dev command: `deno task start`
- Source: https://hono.dev/docs/getting-started/deno (honojs/website@b82c004, retrieved 2026-12-10)
- Since Hono v5.0.3 `serveStatic()` also checks the path returned by `rewriteRequestPath` for `..` segments and backslashes and treats it as not found (404 if nothing else handles it). Source: https://github.com/honojs/hono/releases/tag/v5.0.3

## Related

- [Basic](./basic.md)
- [Supabase Functions](./supabase-functions.md)
- [Netlify](./netlify.md)
