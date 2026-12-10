# Gzip

Compresses the HTTP response body using the gzip compression scheme.

## Signature / Usage

```go
import "github.com/labstack/echo/v5/middleware"

e.Use(middleware.Gzip())

// Custom configuration
e.Use(middleware.GzipWithConfig(middleware.GzipConfig{
  Level: 5,
}))
```

## Options / Props

| Name | Type | Description | Default |
|------|------|--------------|---------|
| `Skipper` | `Skipper` | Determines which requests bypass compression | `DefaultSkipper` |
| `Level` | `int` | Compression level | `-1` |
| `MinLength` | `int` | Response size threshold below which compression is skipped | `0` |

## Notes

- Compressing a short response can increase transmitted data due to gzip format overhead; tune `MinLength` accordingly.
- Use `Skipper` to exclude routes (e.g. metrics endpoints) that shouldn't be compressed.
- Since v5.4.7, `Accept-Encoding` quality values are honored (`gzip;q=0` refuses gzip, `x-gzip` is accepted, substrings such as `notgzip` no longer match), and responses that already have a `Content-Encoding` (for example from a reverse proxy) are passed through instead of compressed twice; a handler that sets `Content-Encoding` itself is assumed to have encoded the body. Also fixed: `Write` reporting more bytes than given at the `MinLength` threshold, a truncated stream when a handler only flushes, and stale `Content-Length` / `Content-Encoding` headers. Source: https://github.com/labstack/echo/releases/tag/v5.4.7 (fetched 2026-12-10).

## Related

- [decompress](./util-decompress.md)
