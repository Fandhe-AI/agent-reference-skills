# Secure Headers Middleware

Sets security-related HTTP response headers with sensible defaults. Modeled after Helmet.js.

## Signature / Usage

```ts
import { secureHeaders } from 'hono/secure-headers'

app.use(secureHeaders())
```

## Options / Props

Each option accepts `true` (enable default), `false` (suppress header), or a custom string value.

| Name | Default Value | Description |
|------|---------------|-------------|
| `xFrameOptions` | `"SAMEORIGIN"` | `X-Frame-Options` header |
| `xXssProtection` | `"0"` | `X-XSS-Protection` header |
| `strictTransportSecurity` | `"max-age=15552000; includeSubDomains"` | `Strict-Transport-Security` header |
| `xContentTypeOptions` | `"nosniff"` | `X-Content-Type-Options` header |
| `xDnsPrefetchControl` | `"off"` | `X-DNS-Prefetch-Control` header |
| `xDownloadOptions` | `"noopen"` | `X-Download-Options` header |
| `xPermittedCrossDomainPolicies` | `"none"` | `X-Permitted-Cross-Domain-Policies` header |
| `crossOriginResourcePolicy` | `"same-origin"` | `Cross-Origin-Resource-Policy` header |
| `crossOriginOpenerPolicy` | `"same-origin"` | `Cross-Origin-Opener-Policy` header |
| `crossOriginEmbedderPolicy` | `false` | `Cross-Origin-Embedder-Policy` header (disabled by default) |
| `originAgentCluster` | `"?1"` | `Origin-Agent-Cluster` header |
| `referrerPolicy` | `"no-referrer"` | `Referrer-Policy` header |
| `contentSecurityPolicy` | — | Object with CSP directives (`defaultSrc`, `scriptSrc`, `styleSrc`, etc.) |
| `contentSecurityPolicyReportOnly` | — | Report-only variant of CSP |
| `trustedTypes` | — | `Trusted-Types` policy name configuration |
| `requireTrustedTypesFor` | — | `Require-Trusted-Types-For` enforcement scope |
| `reportingEndpoints` | — | `Reporting-Endpoints` configuration |
| `overwrite` | `true` | When `false`, a header that the handler set itself is kept instead of being replaced (headers the handler did not set are still added) |
| `permissionsPolicy` | — | Object mapping feature names to arrays of origins or booleans |

## Notes

- The `NONCE` constant (imported from `hono/secure-headers`) generates a unique per-request value for CSP nonces.
- Import `SecureHeadersVariables` for type-safe nonce access via `c.get('secureHeadersNonce')`.
- Be cautious about middleware ordering: later middleware overrides earlier header values for the same header name.
- `permissionsPolicy` is the option name (the official table previously showed `permissionPolicy`). Serialization examples: `fullscreen: ['self']` gives `fullscreen=(self)`, `bluetooth: ['none']` gives `bluetooth=()`, `camera: false` gives `camera=()`, `microphone: true` gives `microphone=*`, `syncXhr: []` gives `sync-xhr=()`.
- The middleware sets its headers after the handler runs, so a header that the handler set itself is replaced; set `overwrite: false` to keep it (Hono v4.13.19+). Example from the official page:

```ts
app.use(secureHeaders({ overwrite: false }))

app.get('/uploads', (c) => {
  // This stricter policy is kept
  c.header('Content-Security-Policy', "default-src 'none'")
  return c.html('<p>user content</p>')
})
```

- Official page fix: in the default-style CSP example `styleSrcAttr` is now `["'none'"]` (it was `['none']`, which is not a valid CSP keyword source), and the custom nonce generator now uses `crypto.getRandomValues()` instead of `Math.random()`.
- Source: https://hono.dev/docs/middleware/builtin/secure-headers (honojs/website@b82c004, retrieved 2026-12-10)

## Related

- [CORS](./cors.md)
- [CSRF](./csrf.md)
