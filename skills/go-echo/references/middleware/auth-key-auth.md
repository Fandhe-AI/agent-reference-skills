# KeyAuth

Authenticates requests using an API key extracted from a configurable source (header, query, form, or cookie).

## Signature / Usage

```go
import "github.com/labstack/echo/v5/middleware"

e.Use(middleware.KeyAuth(func(c *echo.Context, key string, source middleware.ExtractorSource) (bool, error) {
  return key == "valid-key", nil
}))

// Custom lookup source
e.Use(middleware.KeyAuthWithConfig(middleware.KeyAuthConfig{
  KeyLookup: "query:api-key",
  Validator: func(c *echo.Context, key string, source middleware.ExtractorSource) (bool, error) {
    return key == "valid-key", nil
  },
}))
```

## Options / Props

| Name | Type | Description | Default |
|------|------|--------------|---------|
| `Skipper` | `Skipper` | Function to skip middleware execution | `DefaultSkipper` |
| `KeyLookup` | `string` | Extraction pattern `<source>:<name>[:<prefix>]`. Sources: `header`, `query`, `form`, `cookie`. Multiple sources can be comma-separated | `"header:Authorization:Bearer "` |
| `AllowedCheckLimit` | `uint` | Maximum number of `KeyLookup` values to check | — |
| `Validator` | `KeyAuthValidator` | Key validation function (required) | — |
| `ErrorHandler` | `KeyAuthErrorHandler` | Custom error handling function | — |
| `ContinueOnIgnoredError` | `bool` | Continue the chain when `ErrorHandler` returns `nil` | `false` |

## Notes

- By default, missing and invalid keys both return `401 Unauthorized`. The docs site (https://echo.labstack.com/middleware/key-auth/) still says `400 Bad Request` for a missing key. Source: https://github.com/labstack/echo/blob/v5.5.0/middleware/key_auth.go (fetched 2026-12-23).
- `KeyLookup` supports combining multiple sources, e.g. `"header:Authorization,header:X-Api-Key"`.
- When `ErrorHandler` returns `nil`, the handler chain continues only if `ContinueOnIgnoredError` is `true`. Source: https://github.com/labstack/echo/releases/tag/v5.5.0 and https://github.com/labstack/echo/blob/v5.5.0/middleware/key_auth.go (fetched 2026-12-23).

## Related

- [basic-auth](./auth-basic-auth.md)
- [jwt](./auth-jwt.md)
- [rate-limiter](./util-rate-limiter.md)
