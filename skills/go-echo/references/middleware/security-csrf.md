# CSRF

Cross-Site Request Forgery protection combining modern `Sec-Fetch-Site` header validation with traditional token-based fallback.

## Signature / Usage

```go
import "github.com/labstack/echo/v5/middleware"

e.Use(middleware.CSRF())
```

## Options / Props

| Name | Type | Description | Default |
|------|------|--------------|---------|
| `Skipper` | `Skipper` | Function to skip middleware | `DefaultSkipper` |
| `TrustedOrigins` | `[]string` | Allowlist for cross-site requests | — |
| `AllowSecFetchSiteFunc` | function | Custom `Sec-Fetch-Site` validation logic | — |
| `ErrorHandler` | `func(c *echo.Context, err error) error` | Handles a failed `Sec-Fetch-Site` or token check | — |
| `TokenLength` | `uint8` | Generated token length | `32` |
| `TokenLookup` | `string` | Token extraction source | `"header:X-CSRF-Token"` |
| `ContextKey` | `string` | Context storage key for the token | `"csrf"` |
| `CookieName` | `string` | CSRF cookie name | `"_csrf"` |
| `CookieSecure` | `bool` | Secure cookie flag | `false` |
| `CookieHTTPOnly` | `bool` | HTTP-only cookie flag | `false` |
| `CookieSameSite` | `http.SameSite` | SameSite cookie mode | Default mode |

## Notes

- Two-layer defense: modern browsers are checked via `Sec-Fetch-Site` (`same-origin`/`none` allowed, `same-site` and `cross-site` blocked with `403` for unsafe methods unless explicitly allowed); older browsers fall back to token validation only.
- The token is available server-side via context under `ContextKey`, and client-side via the CSRF cookie.
- Since v5.4.2, empty cookie tokens and empty client tokens are rejected in CSRF validation (defense in depth; no new security advisory). Source: https://github.com/labstack/echo/releases/tag/v5.4.2 (fetched 2026-11-14).
- The docs site (https://echo.labstack.com/middleware/csrf/) says `same-site` falls back to token validation, but the source rejects an unsafe `same-site` request with `403` unless `TrustedOrigins` matches its `Origin` or `AllowSecFetchSiteFunc` is set (its result then decides). Source: https://github.com/labstack/echo/blob/v5.5.0/middleware/csrf.go (fetched 2026-12-23).
- Since v5.5.0, `ErrorHandler` is also called when a `Sec-Fetch-Site` check rejects a request, not only for token errors. Return an error or write a response: returning `nil` without writing stops the request without running the next handler and produces an empty `200 OK`. Source: https://github.com/labstack/echo/releases/tag/v5.5.0 and https://github.com/labstack/echo/blob/v5.5.0/middleware/csrf.go (fetched 2026-12-23).

## Related

- [cors](./security-cors.md)
- [secure](./security-secure.md)
