# CSRF Protection Middleware

Protects against Cross-Site Request Forgery by validating the `Origin` or `Sec-Fetch-Site` header on unsafe HTTP methods (POST, PUT, DELETE, PATCH).

## Signature / Usage

```ts
import { csrf } from 'hono/csrf'

app.use(csrf())

// With specific origin
app.use(csrf({ origin: 'https://example.com' }))
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `origin` | `string \| string[] \| ((origin, c) => boolean \| Promise<boolean>)` | Allowed origin(s). Defaults to same origin as request URL. |
| `secFetchSite` | `string \| string[] \| ((secFetchSite, c) => boolean \| Promise<boolean>)` | Allowed `Sec-Fetch-Site` values. Defaults to `'same-origin'` only. |

## Notes

- Only validates unsafe methods (not GET, HEAD, or OPTIONS) with one of these content types: `application/x-www-form-urlencoded`, `multipart/form-data`, `text/plain`, or `text/ping`. A request without a `Content-Type` header is treated as `text/plain`. Source: https://github.com/honojs/hono/blob/v5.0.5/src/middleware/csrf/index.ts
- A request passes if either the `Origin` check or the `Sec-Fetch-Site` check succeeds.
- Old browsers that do not send `Origin` headers, or reverse proxies that strip them, may bypass this middleware. In such cases use CSRF token methods instead.
- For dynamic origin functions, always verify the protocol; never use forward (prefix) matching.
- Since v4.13.16 requests with content type `text/ping` (sent by Chromium's `<a ping>`) are checked against `Origin` and `Sec-Fetch-Site` as well (GHSA-46wx-v44x-9hh2). Source: https://github.com/honojs/hono/releases/tag/v4.13.16
- Source: https://hono.dev/docs/middleware/builtin/csrf (honojs/website@fd04aed, retrieved 2026-12-26)
